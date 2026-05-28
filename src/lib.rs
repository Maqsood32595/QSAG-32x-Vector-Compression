use pyo3::prelude::*;
use std::convert::TryInto;

/**
 * Quantize a float vector into a 1-bit packed representation.
 * Every float val >= 0.0 becomes 1, else 0. 
 * Every 8 bits are packed into a single u8 byte.
 */
#[pyfunction]
fn quantize(vector: Vec<f32>) -> PyResult<Vec<u8>> {
    let mut packed = Vec::with_capacity((vector.len() + 7) / 8);
    let mut current_byte = 0u8;
    
    for (i, &val) in vector.iter().enumerate() {
        let bit_idx = i % 8;
        if val >= 0.0 {
            current_byte |= 1 << (7 - bit_idx);
        }
        if bit_idx == 7 || i == vector.len() - 1 {
            packed.push(current_byte);
            current_byte = 0;
        }
    }
    Ok(packed)
}

/**
 * Compute the bitwise POPCNT Hamming distance between two packed vectors.
 */
#[pyfunction]
fn hamming_distance(v1: Vec<u8>, v2: Vec<u8>) -> PyResult<usize> {
    if v1.len() != v2.len() {
        return Err(pyo3::exceptions::PyValueError::new_err("Vectors must be of the same length"));
    }
    let distance: usize = v1.iter().zip(v2.iter())
        .map(|(&b1, &b2)| (b1 ^ b2).count_ones() as usize)
        .sum();
    Ok(distance)
}

/**
 * Packs a text record into the optimized raw binary database format.
 * Format: [UUID: 16 bytes][Packed Vector: N bytes][Raw Text Length: 4 bytes (u32 Big-Endian)][Raw Text: M bytes]
 */
#[pyfunction]
fn pack_record(uuid_str: String, packed_vector: Vec<u8>, text: String) -> PyResult<Vec<u8>> {
    // Parse UUID string (remove hyphens, ensure 32 hex chars)
    let uuid_hex = uuid_str.replace("-", "");
    if uuid_hex.len() != 32 {
        return Err(pyo3::exceptions::PyValueError::new_err(
            "UUID string must be a 32-character hex representation (with or without hyphens)"
        ));
    }
    
    let mut uuid_bytes = [0u8; 16];
    for i in 0..16 {
        let byte_str = &uuid_hex[i * 2..i * 2 + 2];
        uuid_bytes[i] = u8::from_str_radix(byte_str, 16)
            .map_err(|_| pyo3::exceptions::PyValueError::new_err("Invalid hexadecimal character in UUID string"))?;
    }
    
    let text_bytes = text.as_bytes();
    let text_len = text_bytes.len() as u32;
    
    let mut record = Vec::with_capacity(16 + packed_vector.len() + 4 + text_bytes.len());
    record.extend_from_slice(&uuid_bytes);
    record.extend_from_slice(&packed_vector);
    record.extend_from_slice(&text_len.to_le_bytes());
    record.extend_from_slice(text_bytes);
    
    Ok(record)
}

/**
 * Decodes and searches the binary database using highly optimized POPCNT Hamming distance matching.
 * Performs zero-deserialization passes for instant querying over the database buffer.
 * Returns a list of (uuid_str, distance, text) sorted by distance ascending.
 */
#[pyfunction]
fn search_database(
    query_vector: Vec<u8>,
    database_bytes: Vec<u8>,
    top_k: usize,
) -> PyResult<Vec<(String, usize, String)>> {
    let packed_size = query_vector.len();
    let record_header_size = 16 + packed_size + 4; // UUID (16) + Packed Vector (packed_size) + Text Length (4)
    
    let mut results = Vec::new();
    let mut offset = 0;
    
    while offset + record_header_size <= database_bytes.len() {
        // 1. Extract UUID bytes and build hex representation
        let uuid_bytes = &database_bytes[offset..offset + 16];
        let uuid_str = uuid_bytes.iter().map(|b| format!("{:02x}", b)).collect::<String>();
        
        // 2. Extract and match packed vector
        let vec_start = offset + 16;
        let vec_end = vec_start + packed_size;
        let target_vector = &database_bytes[vec_start..vec_end];
        
        // POPCNT Hamming distance
        let distance: usize = query_vector.iter().zip(target_vector.iter())
            .map(|(&b1, &b2)| (b1 ^ b2).count_ones() as usize)
            .sum();
            
        // 3. Extract text length
        let len_start = vec_end;
        let len_bytes: [u8; 4] = database_bytes[len_start..len_start + 4]
            .try_into()
            .map_err(|_| pyo3::exceptions::PyValueError::new_err("Database format error: unable to parse text length"))?;
        let text_len = u32::from_le_bytes(len_bytes) as usize;
        
        // 4. Extract raw text
        let text_start = len_start + 4;
        let text_end = text_start + text_len;
        if text_end > database_bytes.len() {
            // Reached incomplete record or EOF
            break;
        }
        
        let text_bytes = &database_bytes[text_start..text_end];
        let text = String::from_utf8_lossy(text_bytes).into_owned();
        
        results.push((uuid_str, distance, text));
        
        offset = text_end;
    }
    
    // Sort results by Hamming distance ascending (best matches first)
    results.sort_by_key(|r| r.1);
    results.truncate(top_k);
    
    Ok(results)
}

/**
 * PyO3 Python Module definition
 */
#[pymodule]
fn squeezer(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(quantize, m)?)?;
    m.add_function(wrap_pyfunction!(hamming_distance, m)?)?;
    m.add_function(wrap_pyfunction!(pack_record, m)?)?;
    m.add_function(wrap_pyfunction!(search_database, m)?)?;
    Ok(())
}
