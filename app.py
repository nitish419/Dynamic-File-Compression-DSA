import streamlit as st
import os
import tempfile
from src.huffman import HuffmanCoding

st.set_page_config(page_title="File Compressor Pro", layout="centered")

st.title("🗜️ Dynamic File Compression")
st.write("Upload a `.txt` file to compress it using the Huffman Coding algorithm.")

uploaded_file = st.file_uploader("Choose a .txt file", type=["txt"])

if uploaded_file is not None:
    # Save uploaded file to a temporary location
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as temp_input:
        temp_input.write(uploaded_file.read())
        temp_input_path = temp_input.name

    if st.button("Compress File"):
        st.info("Compressing... Please wait.")
        
        output_path = temp_input_path.replace(".txt", ".bin")
        
        try:
            # Run your existing backend
            huffman = HuffmanCoding(temp_input_path)
            huffman.compress(output_path)
            
            # Analytics
            original_size = os.path.getsize(temp_input_path)
            compressed_size = os.path.getsize(output_path)
            ratio = (1 - (compressed_size / original_size)) * 100
            
            st.success("Compression Successful!")
            
            # Show Metrics
            col1, col2, col3 = st.columns(3)
            col1.metric("Original Size", f"{original_size} bytes")
            col2.metric("Compressed Size", f"{compressed_size} bytes")
            col3.metric("Space Saved", f"{ratio:.2f}%")
            
            # Provide Download Button
            with open(output_path, "rb") as file:
                st.download_button(
                    label="Download Compressed File (.bin)",
                    data=file,
                    file_name="compressed_output.bin",
                    mime="application/octet-stream"
                )
        except Exception as e:
            st.error(f"An error occurred: {e}")
