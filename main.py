import os
from src.huffman import HuffmanCoding

def main():
    print("--- Dynamic File Compression Utility ---")
    
    # Define file paths
    input_file = "input_files/sample.txt"
    compressed_file = "compressed_files/sample.bin"
    decompressed_file = "decompressed_files/sample_recovered.txt"

    # Ensure input file exists for testing
    if not os.path.exists(input_file):
        with open(input_file, 'w') as f:
            f.write("This is a sample text file for the Dynamic File Compression Utility. " * 50)
        print(f"Created dummy file at {input_file}")

    # Initialize Utility
    huffman = HuffmanCoding(input_file)

    # Compress
    print("\nStarting Compression...")
    huffman.compress(compressed_file)

    # Decompress
    print("\nStarting Decompression...")
    huffman.decompress(compressed_file, decompressed_file)

    # Calculate Sizes
    original_size = os.path.getsize(input_file)
    compressed_size = os.path.getsize(compressed_file)
    ratio = (1 - (compressed_size / original_size)) * 100

    print("\n--- Compression Report ---")
    print(f"Original Size:   {original_size} bytes")
    print(f"Compressed Size: {compressed_size} bytes")
    print(f"Space Saved:     {ratio:.2f}%")

if __name__ == "__main__":
    main()