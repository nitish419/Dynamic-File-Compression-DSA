import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
from src.huffman import HuffmanCoding

# --- UI Configuration ---
ctk.set_appearance_mode("Dark")  # Options: "System", "Dark", "Light"
ctk.set_default_color_theme("blue")  # Options: "blue", "green", "dark-blue"

class CompressorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Dynamic File Compression Utility")
        self.geometry("600x500")
        self.resizable(False, False)

        # Variables
        self.selected_file_path = None

        # --- Title Section ---
        self.title_label = ctk.CTkLabel(self, text="File Compressor Pro", font=ctk.CTkFont(size=28, weight="bold"))
        self.title_label.pack(pady=(30, 10))

        self.subtitle_label = ctk.CTkLabel(self, text="Powered by Huffman Coding", text_color="gray")
        self.subtitle_label.pack(pady=(0, 20))

        # --- File Selection Section ---
        self.file_frame = ctk.CTkFrame(self)
        self.file_frame.pack(pady=10, padx=40, fill="x")

        self.file_label = ctk.CTkLabel(self.file_frame, text="No file selected...", font=ctk.CTkFont(slant="italic"))
        self.file_label.pack(side="left", padx=20, pady=15)

        self.browse_btn = ctk.CTkButton(self.file_frame, text="Browse File", command=self.browse_file)
        self.browse_btn.pack(side="right", padx=20, pady=15)

        # --- Action Buttons Section ---
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.pack(pady=20)

        self.compress_btn = ctk.CTkButton(self.action_frame, text="Compress (.txt to .bin)", width=200, height=40, command=self.compress_file)
        self.compress_btn.pack(side="left", padx=10)

        self.decompress_btn = ctk.CTkButton(self.action_frame, text="Decompress (.bin to .txt)", width=200, height=40, fg_color="#2b8a3e", hover_color="#21662f", command=self.decompress_file)
        self.decompress_btn.pack(side="right", padx=10)

        # --- Console / Analytics Output ---
        self.console = ctk.CTkTextbox(self, width=520, height=150, font=ctk.CTkFont(family="Consolas", size=12))
        self.console.pack(pady=10)
        self.console.insert("0.0", "System ready. Please select a file to begin...\n")
        self.console.configure(state="disabled") # Make it read-only

    # --- Functions ---
    def log_to_console(self, text):
        self.console.configure(state="normal")
        self.console.insert("end", text + "\n")
        self.console.see("end") # Auto-scroll to bottom
        self.console.configure(state="disabled")

    def browse_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.selected_file_path = file_path
            filename = os.path.basename(file_path)
            self.file_label.configure(text=f"Selected: {filename}")
            self.log_to_console(f"[*] Loaded file: {filename}")

    def compress_file(self):
        if not self.selected_file_path:
            messagebox.showwarning("Error", "Please select a file first!")
            return

        if not self.selected_file_path.endswith('.txt'):
            messagebox.showwarning("Error", "Please select a .txt file to compress.")
            return

        self.log_to_console("\n[*] Starting compression...")
        
        # Determine output path
        base_name = os.path.basename(self.selected_file_path)
        name_only = os.path.splitext(base_name)[0]
        output_path = os.path.join("compressed_files", f"{name_only}_compressed.bin")

        try:
            huffman = HuffmanCoding(self.selected_file_path)
            huffman.compress(output_path)
            
            # Analytics
            original_size = os.path.getsize(self.selected_file_path)
            compressed_size = os.path.getsize(output_path)
            ratio = (1 - (compressed_size / original_size)) * 100

            self.log_to_console(f"[+] Success! File saved to: {output_path}")
            self.log_to_console(f"    Original Size: {original_size} bytes")
            self.log_to_console(f"    Compressed Size: {compressed_size} bytes")
            self.log_to_console(f"    Space Saved: {ratio:.2f}% 🚀")
        except Exception as e:
            self.log_to_console(f"[-] Error during compression: {str(e)}")

    def decompress_file(self):
        if not self.selected_file_path:
            messagebox.showwarning("Error", "Please select a file first!")
            return

        if not self.selected_file_path.endswith('.bin'):
            messagebox.showwarning("Error", "Please select a .bin file to decompress.")
            return

        self.log_to_console("\n[*] Starting decompression...")
        
        # Determine output path
        base_name = os.path.basename(self.selected_file_path)
        name_only = base_name.replace('_compressed.bin', '')
        output_path = os.path.join("decompressed_files", f"{name_only}_decompressed.txt")

        try:
            # For decompression, the input_path in HuffmanCoding is essentially ignored in our setup 
            # as it relies on the direct path passed to the decompress function.
            huffman = HuffmanCoding(self.selected_file_path) 
            huffman.decompress(self.selected_file_path, output_path)
            
            self.log_to_console(f"[+] Success! File decompressed to: {output_path}")
        except Exception as e:
            self.log_to_console(f"[-] Error during decompression: {str(e)}")

if __name__ == "__main__":
    # Ensure directories exist
    for folder in ['compressed_files', 'decompressed_files']:
        os.makedirs(folder, exist_ok=True)
        
    app = CompressorApp()
    app.mainloop()