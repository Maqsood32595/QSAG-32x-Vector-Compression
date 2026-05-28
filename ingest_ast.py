import os
import re
import sys
import uuid
import requests
from tree_sitter import Language, Parser
import tree_sitter_javascript
import tree_sitter_html
import tree_sitter_css

# Target configurations
TARGET_DIRS = [
    r"d:\Scout Personal Site\Polygot\fractaldental\client",
    r"d:\Scout Personal Site\Polygot\fractaldental\server"
]
BASE_WORKSPACE = r"d:\Scout Personal Site\Polygot\fractaldental"
API_URL = "http://127.0.0.1:8000"

def get_node_name(node, code):
    """Extracts a human-readable identifier name for the function or method node."""
    if node.type == 'class_declaration':
        for child in node.children:
            if child.type == 'identifier':
                return code[child.start_byte:child.end_byte]
    elif node.type == 'function_declaration':
        for child in node.children:
            if child.type == 'identifier':
                return code[child.start_byte:child.end_byte]
    elif node.type == 'method_definition':
        for child in node.children:
            if child.type in ('property_identifier', 'identifier'):
                return code[child.start_byte:child.end_byte]
    elif node.type in ('arrow_function', 'function_expression'):
        parent = node.parent
        if parent:
            if parent.type == 'variable_declarator':
                for child in parent.children:
                    if child.type == 'identifier':
                        return code[child.start_byte:child.end_byte]
            elif parent.type == 'pair':
                for child in parent.children:
                    if child.type in ('property_identifier', 'identifier'):
                        return code[child.start_byte:child.end_byte]
            elif parent.type == 'assignment_expression':
                left = parent.children[0]
                return code[left.start_byte:left.end_byte]
    return None

def extract_js_chunks(node, code, context_stack=[]):
    """Recursively extracts JS function & method nodes as independent chunks."""
    chunks = []
    is_chunk = False
    name = None
    target_node = node
    
    if node.type in ('function_declaration', 'method_definition'):
        is_chunk = True
        name = get_node_name(node, code)
    elif node.type in ('arrow_function', 'function_expression'):
        name = get_node_name(node, code)
        if name is not None:
            is_chunk = True
            # Adjust range to capture declaration and variable/property names
            parent = node.parent
            if parent:
                if parent.type == 'pair':
                    target_node = parent
                elif parent.type == 'variable_declarator':
                    # Single variable declarations get matched with their statement wrapper
                    grandparent = parent.parent
                    if grandparent and grandparent.type in ('lexical_declaration', 'variable_declaration') and len(grandparent.children) <= 3:
                        target_node = grandparent
                    else:
                        target_node = parent
                elif parent.type == 'assignment_expression':
                    target_node = parent
        elif (node.end_byte - node.start_byte) >= 80:
            is_chunk = True
            name = "anonymous"
            
    new_context = list(context_stack)
    if name:
        new_context.append(name)
    elif is_chunk:
        new_context.append("anonymous")
        
    if is_chunk:
        chunks.append({
            'name': name or "anonymous",
            'context': '.'.join(context_stack),
            'start_byte': target_node.start_byte,
            'end_byte': target_node.end_byte,
            'type': target_node.type
        })
        
    for child in node.children:
        chunks.extend(extract_js_chunks(child, code, new_context))
        
    return chunks

def merge_intervals(intervals):
    """Merges overlapping/nested byte ranges to compute covered code regions."""
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda x: x[0])
    merged = [intervals[0]]
    for current in intervals[1:]:
        prev_start, prev_end = merged[-1]
        curr_start, curr_end = current
        if curr_start <= prev_end:
            merged[-1] = (prev_start, max(prev_end, curr_end))
        else:
            merged.append(current)
    return merged

def get_uncovered_ranges(total_length, covered_intervals):
    """Returns disjoint byte ranges not covered by any chunk."""
    merged = merge_intervals(covered_intervals)
    uncovered = []
    last_end = 0
    for start, end in merged:
        if start > last_end:
            uncovered.append((last_end, start))
        last_end = max(last_end, end)
    if last_end < total_length:
        uncovered.append((last_end, total_length))
    return uncovered

def is_meaningful_code(text):
    """Determines if a block of code has meaningful contents rather than just punctuation."""
    text_strip = text.strip()
    if not text_strip:
        return False
    # Strip comments, punctuation, and whitespace
    text_no_comments = re.sub(r'/\*.*?\*/|//.*', '', text_strip, flags=re.DOTALL)
    cleaned = re.sub(r'[\s,;{}()[\]\.\'":`\-+=*&|!<>?%^~]', '', text_no_comments)
    if len(cleaned) < 5:
        # Allow short commands or keywords
        if not re.search(r'\w{2,}', cleaned):
            return False
    return True

def chunk_text_by_length(text, chunk_size=1000):
    """Splits text trying to fit near chunk_size, splitting long lines if necessary."""
    chunks = []
    lines = text.splitlines(keepends=True)
    current = []
    current_len = 0
    for line in lines:
        if len(line) > chunk_size:
            if current:
                chunks.append("".join(current))
                current = []
                current_len = 0
            for i in range(0, len(line), chunk_size):
                chunks.append(line[i:i+chunk_size])
        else:
            if current_len + len(line) > chunk_size and current:
                chunks.append("".join(current))
                current = [line]
                current_len = len(line)
            else:
                current.append(line)
                current_len += len(line)
    if current:
        chunks.append("".join(current))
    return chunks

def chunk_js(code, rel_path, parser):
    """Parses Javascript and returns fully formatted chunks."""
    tree = parser.parse(bytes(code, "utf-8"))
    chunks = extract_js_chunks(tree.root_node, code, [])
    
    final_chunks = []
    covered_ranges = []
    
    for c in chunks:
        start, end = c['start_byte'], c['end_byte']
        chunk_code = code[start:end]
        header = f"// File: {rel_path}\n"
        if c['context']:
            header += f"// Context: {c['context']}\n"
        final_chunks.append(header + chunk_code)
        covered_ranges.append((start, end))
        
    uncovered = get_uncovered_ranges(len(code), covered_ranges)
    for start, end in uncovered:
        text = code[start:end]
        if is_meaningful_code(text):
            sub_chunks = chunk_text_by_length(text, chunk_size=1000)
            for sub in sub_chunks:
                header = f"// File: {rel_path}\n// Context: Global Module Scope\n"
                final_chunks.append(header + sub)
                
    return final_chunks

def chunk_css(code, rel_path, parser):
    """Parses CSS and returns rule_set / global chunks."""
    tree = parser.parse(bytes(code, "utf-8"))
    
    final_chunks = []
    covered_ranges = []
    
    def extract_css_nodes(node):
        nodes = []
        if node.type in ('rule_set', 'media_rule'):
            nodes.append(node)
        for child in node.children:
            nodes.extend(extract_css_nodes(child))
        return nodes
        
    nodes = extract_css_nodes(tree.root_node)
    
    for node in nodes:
        start, end = node.start_byte, node.end_byte
        chunk_code = code[start:end]
        header = f"/* File: {rel_path} */\n"
        final_chunks.append(header + chunk_code)
        covered_ranges.append((start, end))
        
    uncovered = get_uncovered_ranges(len(code), covered_ranges)
    for start, end in uncovered:
        text = code[start:end]
        if is_meaningful_code(text):
            sub_chunks = chunk_text_by_length(text, chunk_size=1000)
            for sub in sub_chunks:
                header = f"/* File: {rel_path} | Context: Global/Imports */\n"
                final_chunks.append(header + sub)
                
    return final_chunks

def chunk_html(code, rel_path, html_parser, js_parser, css_parser):
    """Parses HTML, processes inline JS/CSS with their respective parsers, and chunks markup."""
    tree = html_parser.parse(bytes(code, "utf-8"))
    
    final_chunks = []
    covered_ranges = []
    
    def walk_html(node):
        if node.type == 'script_element':
            raw_text = None
            for child in node.children:
                if child.type == 'raw_text':
                    raw_text = child
                    break
            if raw_text:
                js_code = code[raw_text.start_byte:raw_text.end_byte]
                js_rel_path = f"{rel_path}#script"
                js_chunks = chunk_js(js_code, js_rel_path, js_parser)
                final_chunks.extend(js_chunks)
            covered_ranges.append((node.start_byte, node.end_byte))
            
        elif node.type == 'style_element':
            raw_text = None
            for child in node.children:
                if child.type == 'raw_text':
                    raw_text = child
                    break
            if raw_text:
                css_code = code[raw_text.start_byte:raw_text.end_byte]
                css_rel_path = f"{rel_path}#style"
                css_chunks = chunk_css(css_code, css_rel_path, css_parser)
                final_chunks.extend(css_chunks)
            covered_ranges.append((node.start_byte, node.end_byte))
            
        for child in node.children:
            walk_html(child)
            
    walk_html(tree.root_node)
    
    uncovered = get_uncovered_ranges(len(code), covered_ranges)
    for start, end in uncovered:
        text = code[start:end]
        if is_meaningful_code(text):
            sub_chunks = chunk_text_by_length(text, chunk_size=1000)
            for sub in sub_chunks:
                header = f"<!-- File: {rel_path} | Context: Markup -->\n"
                final_chunks.append(header + sub)
                
    return final_chunks

def chunk_md(code, rel_path):
    """Groups markdown content logically by markdown headings."""
    lines = code.splitlines(keepends=True)
    chunks = []
    
    current_header = "Intro"
    current_lines = []
    
    def flush_block(header_name, block_lines):
        content = "".join(block_lines)
        if is_meaningful_code(content):
            sub_chunks = chunk_text_by_length(content, chunk_size=1000)
            for sub in sub_chunks:
                h = f"# File: {rel_path} | Section: {header_name}\n"
                chunks.append(h + sub)

    for line in lines:
        match = re.match(r'^(#{1,6})\s+(.*)$', line)
        if match:
            if current_lines:
                flush_block(current_header, current_lines)
            current_header = match.group(2).strip()
            current_lines = [line]
        else:
            current_lines.append(line)
            
    if current_lines:
        flush_block(current_header, current_lines)
        
    return chunks

def main():
    # Initialize Languages and Parsers
    JS_LANG = Language(tree_sitter_javascript.language())
    HTML_LANG = Language(tree_sitter_html.language())
    CSS_LANG = Language(tree_sitter_css.language())
    
    js_parser = Parser(JS_LANG)
    html_parser = Parser(HTML_LANG)
    css_parser = Parser(CSS_LANG)
    
    # 1. Reset current database
    print("Resetting current database...")
    try:
        res = requests.post(f"{API_URL}/reset")
        if res.status_code == 200:
            print("Database reset successfully.")
        else:
            print(f"Error resetting database: {res.text}")
            sys.exit(1)
    except Exception as e:
        print(f"Failed to connect to embedder server at {API_URL}: {e}")
        sys.exit(1)
        
    # 2. Collect and parse files
    total_files = 0
    total_chunks = 0
    
    print("Starting AST Ingestion of codebase...")
    
    for target_dir in TARGET_DIRS:
        for root, dirs, files in os.walk(target_dir):
            if 'node_modules' in dirs:
                dirs.remove('node_modules')
            if '.git' in dirs:
                dirs.remove('.git')
                
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext not in ('.js', '.html', '.css', '.md'):
                    continue
                    
                if file.endswith('.min.js'):
                    print(f"Skipping minified third-party file: {file}")
                    continue
                    
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, BASE_WORKSPACE).replace('\\', '/')
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                except Exception as e:
                    print(f"Failed to read file {file_path}: {e}")
                    continue
                    
                # Run appropriate chunker
                if ext == '.js':
                    chunks = chunk_js(content, rel_path, js_parser)
                elif ext == '.css':
                    chunks = chunk_css(content, rel_path, css_parser)
                elif ext == '.html':
                    chunks = chunk_html(content, rel_path, html_parser, js_parser, css_parser)
                elif ext == '.md':
                    chunks = chunk_md(content, rel_path)
                else:
                    continue
                    
                total_files += 1
                
                for idx, chunk in enumerate(chunks):
                    # Deterministic UUID per chunk
                    chunk_uuid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{rel_path}_{idx}"))
                    
                    payload = {
                        "id": chunk_uuid,
                        "text": chunk
                    }
                    
                    try:
                        res = requests.post(f"{API_URL}/ingest", json=payload)
                        if res.status_code == 200:
                            total_chunks += 1
                        else:
                            print(f"Error ingesting chunk {idx} of {rel_path}: {res.text}")
                    except Exception as e:
                        print(f"Connection failed for chunk {idx} of {rel_path}: {e}")
                        
                print(f"Processed: {rel_path} ({len(chunks)} chunks)")
                
    print(f"\nIngestion finished! Processed {total_files} files, generated {total_chunks} total chunks.")

if __name__ == "__main__":
    main()
