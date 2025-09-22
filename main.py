import customtkinter as ctk
import tkinter.filedialog as fd
import base64
import zlib
import os
import mimetypes
from PIL import Image

class Base64ConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window Configuration
        self.title("Base64 File Converter with Zlib Compression")
        self.geometry("600x480")  # Made taller for logo
        self.resizable(True, True)
        
        # Logo and Title
        self.setup_logo()
        
        # Tabs for Encode/Decode
        self.tab_view = ctk.CTkTabview(self, width=550, height=300)  # Made shorter to accommodate logo
        self.tab_view.pack(padx=20, pady=(10, 20))
        
        # Add tabs
        self.encode_tab = self.tab_view.add("Encode (File → Base64)")
        self.decode_tab = self.tab_view.add("Decode (Base64 → File)")
        
        # Encode Tab Elements
        self.setup_encode_tab()
        
        # Decode Tab Elements
        self.setup_decode_tab()
        
        # Status Label
        self.status_label = ctk.CTkLabel(self, text="", text_color="gray")
        self.status_label.pack(pady=10)
        
        # MIME Type Variables
        self.input_mime_type = None
        self.original_filename = None
        self.decoded_mime_type = None
        
        # Set window icon (optional)
        self.set_window_icon()
    
    def setup_logo(self):
        """Setup logo and app title"""
        try:
            # Try to load logo from assets folder
            logo_image = Image.open("assets/logo.png")
            logo_image = logo_image.resize((80, 80), Image.Resampling.LANCZOS)
            
            # Create CTkImage
            self.logo_ctk = ctk.CTkImage(
                light_image=logo_image,
                dark_image=logo_image,
                size=(80, 80)
            )
            
            # Logo Label
            self.logo_label = ctk.CTkLabel(self, image=self.logo_ctk, text="")
            self.logo_label.pack(pady=(20, 5))
            
            # App Title under logo
            self.title_label = ctk.CTkLabel(
                self,
                text="Base64 File Converter",
                font=ctk.CTkFont(size=18, weight="bold")
            )
            self.title_label.pack(pady=(0, 15))
            
        except (FileNotFoundError, Exception) as e:
            print(f"Logo could not be loaded: {e}")
            # Fallback: Emoji + text title
            self.title_label = ctk.CTkLabel(
                self,
                text="🔄 Base64 File Converter",
                font=ctk.CTkFont(size=18, weight="bold")
            )
            self.title_label.pack(pady=(20, 15))
    
    def set_window_icon(self):
        """Set window icon (taskbar)"""
        try:
            self.iconbitmap("assets/icon.ico")
        except:
            pass  # No icon available
    
    def setup_encode_tab(self):
        # Input File Selection
        self.input_file_btn = ctk.CTkButton(
            self.encode_tab, 
            text="Select Input File",
            command=self.select_input_file
        )
        self.input_file_btn.pack(pady=10)
        
        # Start Button
        self.encode_start_btn = ctk.CTkButton(
            self.encode_tab,
            text="Convert",
            command=self.auto_generate_and_convert
        )
        self.encode_start_btn.pack(pady=20)
        
        # Status Label for Encode
        self.encode_status = ctk.CTkLabel(self.encode_tab, text="")
        self.encode_status.pack(pady=10)
    
    def setup_decode_tab(self):
        # Base64 File Selection
        self.base64_file_btn = ctk.CTkButton(
            self.decode_tab,
            text="Select Base64 File",
            command=self.select_base64_file
        )
        self.base64_file_btn.pack(pady=10)
        
        # Start Button
        self.decode_start_btn = ctk.CTkButton(
            self.decode_tab,
            text="Restore",
            command=self.auto_generate_and_decode
        )
        self.decode_start_btn.pack(pady=20)
        
        # Status Label for Decode
        self.decode_status = ctk.CTkLabel(self.decode_tab, text="")
        self.decode_status.pack(pady=10)
    
    # --- Encode Functionality ---
    def select_input_file(self):
        self.input_path = fd.askopenfilename(
            title="Select Input File",
            filetypes=[("All Files", "*.*")]
        )
        if self.input_path:
            # Detect MIME type and original filename
            self.input_mime_type, _ = mimetypes.guess_type(self.input_path)
            self.original_filename = os.path.basename(self.input_path)
            self.input_file_btn.configure(text=f"Selected: {self.original_filename}")
    
    def auto_generate_and_convert(self):
        if not hasattr(self, 'input_path'):
            self.show_error("Please select an input file first!")
            return
        
        # Automatically generate output file (same directory)
        base_dir = os.path.dirname(self.input_path)
        encoded_filename = f"{os.path.splitext(self.original_filename)[0]}_encoded.txt"
        self.output_path = os.path.join(base_dir, encoded_filename)
        
        try:
            # Read and compress file
            with open(self.input_path, 'rb') as f:
                data = f.read()
            compressed = zlib.compress(data)
            
            # Convert to Base64
            base64_data = base64.b64encode(compressed).decode('ascii')
            
            # Write header with MIME type and original filename
            header = f"# MIME-Type: {self.input_mime_type}\n# Original-Filename: {self.original_filename}\n"
            full_content = header + base64_data
            
            # Save to file
            with open(self.output_path, 'w') as f_out:
                f_out.write(full_content)
            
            # Show success
            orig_size = len(data)
            comp_size = len(compressed)
            base64_size = len(base64_data)
            self.encode_status.configure(
                text=f"Success!\nOriginal: {orig_size} bytes\nCompressed: {comp_size} bytes\nBase64: {base64_size} characters\nSaved as: {os.path.basename(self.output_path)}",
                text_color="green"
            )
            self.update_status(f"File successfully converted: {os.path.basename(self.output_path)}")
        
        except Exception as e:
            self.show_error(f"Conversion Error: {str(e)}")
    
    # --- Decode Functionality ---
    def select_base64_file(self):
        self.base64_path = fd.askopenfilename(
            title="Select Base64 File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if self.base64_path:
            # Parse headers
            try:
                with open(self.base64_path, 'r') as f:
                    lines = f.readlines()
                    
                    # Extract MIME type
                    mime_line = next((line for line in lines if line.startswith("# MIME-Type:")), None)
                    if mime_line:
                        self.decoded_mime_type = mime_line.split(": ")[1].strip()
                    
                    # Extract original filename
                    filename_line = next((line for line in lines if line.startswith("# Original-Filename:")), None)
                    if filename_line:
                        self.original_filename = filename_line.split(": ")[1].strip()
                    
                    # Extract Base64 data (everything after headers)
                    base64_data = ''.join(lines[len([mime_line, filename_line]):]).strip()
                
                self.base64_file_btn.configure(text=f"Selected: {os.path.basename(self.base64_path)}")
            except Exception as e:
                self.show_error(f"Error reading Base64 file: {str(e)}")
    
    def auto_generate_and_decode(self):
        if not hasattr(self, 'base64_path'):
            self.show_error("Please select a Base64 file first!")
            return
        
        # Automatically generate output file (same directory)
        base_dir = os.path.dirname(self.base64_path)
        
        # Reconstruct filename with prefix
        if self.original_filename:
            output_filename = f"restored_{self.original_filename}"
        else:
            base_name = os.path.splitext(os.path.basename(self.base64_path))[0].replace("_encoded", "")
            output_filename = f"restored_{base_name}"
        
        # Check if output filename already has extension
        _, current_ext = os.path.splitext(output_filename)
        
        # Determine extension based on MIME type
        if self.decoded_mime_type and not current_ext:
            ext = mimetypes.guess_extension(self.decoded_mime_type) or ""  # Fixed typo here!
        else:
            ext = ""
        
        self.decode_output_path = os.path.join(base_dir, output_filename + ext)
        
        try:
            # Read Base64 file (including header)
            with open(self.base64_path, 'r') as f:
                content = f.read()
            
            # Extract Base64 data (after headers)
            base64_data = content.split('\n', 2)[-1].strip()
            
            # Decode from Base64
            compressed = base64.b64decode(base64_data)
            
            # Decompress
            data = zlib.decompress(compressed)
            
            # Save to file
            with open(self.decode_output_path, 'wb') as f_out:
                f_out.write(data)
            
            # Show success
            orig_size = len(data)
            comp_size = len(compressed)
            base64_size = len(base64_data)
            self.decode_status.configure(
                text=f"Success!\nBase64: {base64_size} characters\nDecompressed: {comp_size} bytes\nOriginal: {orig_size} bytes\nRestored as: {os.path.basename(self.decode_output_path)}",
                text_color="green"
            )
            self.update_status(f"File successfully restored: {os.path.basename(self.decode_output_path)}")
        
        except Exception as e:
            self.show_error(f"Restoration Error: {str(e)}")
    
    def show_error(self, message):
        self.encode_status.configure(text=message, text_color="red")
        self.decode_status.configure(text=message, text_color="red")
        self.update_status(message, error=True)
    
    def update_status(self, message, error=False):
        color = "red" if error else "gray"
        self.status_label.configure(text=message, text_color=color)

# Application Start
if __name__ == "__main__":
    app = Base64ConverterApp()
    app.mainloop()