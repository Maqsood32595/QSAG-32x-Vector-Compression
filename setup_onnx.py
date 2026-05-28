import os
import urllib.request
import sys

MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model')

# URLs for Xenova/all-MiniLM-L6-v2 (specifically converted and optimized for ONNX runtime)
FILES_TO_DOWNLOAD = {
    'model.onnx': 'https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/main/onnx/model.onnx',
    'tokenizer.json': 'https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/main/tokenizer.json',
    'tokenizer_config.json': 'https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/main/tokenizer_config.json',
    'vocab.txt': 'https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/main/vocab.txt',
    'special_tokens_map.json': 'https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/main/special_tokens_map.json'
}

def download_progress(block_num, block_size, total_size):
    read_so_far = block_num * block_size
    if total_size > 0:
        percent = min(100.0, read_so_far * 100 / total_size)
        sys.stdout.write(f"\rDownloading... {percent:.1f}% ({read_so_far / (1024*1024):.2f}MB / {total_size / (1024*1024):.2f}MB)")
    else:
        sys.stdout.write(f"\rDownloading... ({read_so_far / (1024*1024):.2f}MB)")
    sys.stdout.flush()

def setup():
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
        print(f"Created model directory: {MODEL_DIR}")

    print("Initiating local ONNX model acquisition sequence...")
    
    for filename, url in FILES_TO_DOWNLOAD.items():
        target_path = os.path.join(MODEL_DIR, filename)
        if os.path.exists(target_path):
            print(f"[OK] {filename} already exists in {MODEL_DIR}")
            continue

        print(f"\nFetching {filename} from {url}...")
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req) as response, open(target_path, 'wb') as out_file:
                total_size = int(response.info().get('Content-Length', 0))
                block_size = 1024 * 8
                block_num = 0
                
                while True:
                    buffer = response.read(block_size)
                    if not buffer:
                        break
                    out_file.write(buffer)
                    block_num += 1
                    download_progress(block_num, block_size, total_size)
            
            print(f"\n[OK] Successfully downloaded {filename}")
        except Exception as e:
            print(f"\n[ERROR] Failed to download {filename}: {e}")
            if os.path.exists(target_path):
                os.remove(target_path)
            sys.exit(1)

    print("\n[OK] Local ONNX model environment successfully initialized!")

if __name__ == '__main__':
    # Force stdout to be utf-8 or ascii friendly
    sys.stdout.reconfigure(encoding='utf-8')
    setup()

