#!/usr/bin/env python3
"""
Simple GUI version of the Metadata Extractor - Debug Version
This is a simplified version to help identify and fix issues
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import sys
import os
from pathlib import Path

def test_imports():
    """Test if all required modules are available"""
    try:
        # Test basic imports first
        import pandas
        import json
        import csv
        print("✓ Basic modules imported")
        
        # Test optional imports
        try:
            from PIL import Image
            print("✓ PIL available")
        except ImportError:
            print("⚠ PIL not available")
        
        try:
            import exifread
            print("✓ ExifRead available")
        except ImportError:
            print("⚠ ExifRead not available")
        
        try:
            import mutagen
            print("✓ Mutagen available")
        except ImportError:
            print("⚠ Mutagen not available")
        
        # Test main module
        try:
            from metadata_extractor import MetadataExtractor
            print("✓ MetadataExtractor imported successfully")
            return True
        except ImportError as e:
            print(f"✗ Failed to import MetadataExtractor: {e}")
            return False
    except Exception as e:
        print(f"✗ Import test failed: {e}")
        return False

class SimpleMetadataGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Metadata Extractor - Simple GUI")
        self.root.geometry("600x400")
        
        # Test imports first
        print("Testing imports...")
        if not test_imports():
            messagebox.showerror("Error", "Failed to import required modules. Check console for details.")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup a simple user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Metadata Extractor Tool", 
                 font=("Arial", 16, "bold")).pack(pady=(0, 20))
        
        # Input selection
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(input_frame, text="Input Directory:").pack(side=tk.LEFT)
        self.input_var = tk.StringVar(value="input_files")
        ttk.Entry(input_frame, textvariable=self.input_var, width=40).pack(side=tk.LEFT, padx=10)
        ttk.Button(input_frame, text="Browse", command=self.browse_input).pack(side=tk.LEFT)
        
        # Output selection
        output_frame = ttk.Frame(main_frame)
        output_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(output_frame, text="Output Directory:").pack(side=tk.LEFT)
        self.output_var = tk.StringVar(value="output")
        ttk.Entry(output_frame, textvariable=self.output_var, width=40).pack(side=tk.LEFT, padx=10)
        ttk.Button(output_frame, text="Browse", command=self.browse_output).pack(side=tk.LEFT)
        
        # Options
        options_frame = ttk.LabelFrame(main_frame, text="Export Options", padding="10")
        options_frame.pack(fill=tk.X, pady=20)
        
        self.json_var = tk.BooleanVar(value=True)
        self.csv_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="Export JSON", variable=self.json_var).pack(side=tk.LEFT)
        ttk.Checkbutton(options_frame, text="Export CSV", variable=self.csv_var).pack(side=tk.LEFT)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Run Extraction", command=self.run_extraction).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="Test Setup", command=self.test_setup).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="Quit", command=self.root.quit).pack(side=tk.LEFT, padx=10)
        
        # Status
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(main_frame, textvariable=self.status_var).pack(pady=10)
    
    def browse_input(self):
        """Browse for input directory"""
        directory = filedialog.askdirectory(title="Select Input Directory")
        if directory:
            self.input_var.set(directory)
    
    def browse_output(self):
        """Browse for output directory"""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_var.set(directory)
    
    def test_setup(self):
        """Test if everything is set up correctly"""
        self.status_var.set("Testing setup...")
        self.root.update()
        
        try:
            from metadata_extractor import MetadataExtractor
            
            # Check directories
            input_dir = Path(self.input_var.get())
            if not input_dir.exists():
                messagebox.showwarning("Warning", f"Input directory does not exist: {input_dir}")
                return
            
            # Create output directory if it doesn't exist
            output_dir = Path(self.output_var.get())
            output_dir.mkdir(exist_ok=True)
            
            # Test extractor creation
            extractor = MetadataExtractor(str(input_dir), str(output_dir))
            
            # Count files
            file_count = 0
            for root, dirs, files in os.walk(input_dir):
                file_count += len(files)
            
            message = f"Setup test passed!\n\nInput: {input_dir}\nOutput: {output_dir}\nFiles found: {file_count}"
            messagebox.showinfo("Test Results", message)
            self.status_var.set("Test passed - Ready to run")
            
        except Exception as e:
            messagebox.showerror("Test Failed", f"Setup test failed: {e}")
            self.status_var.set("Test failed")
    
    def run_extraction(self):
        """Run the metadata extraction"""
        try:
            self.status_var.set("Running extraction...")
            self.root.update()
            
            from metadata_extractor import MetadataExtractor
            
            # Validate inputs
            if not self.json_var.get() and not self.csv_var.get():
                messagebox.showerror("Error", "Please select at least one export format!")
                return
            
            input_dir = Path(self.input_var.get())
            if not input_dir.exists():
                messagebox.showerror("Error", f"Input directory does not exist: {input_dir}")
                return
            
            # Create extractor and run
            extractor = MetadataExtractor(str(input_dir), self.output_var.get())
            results = extractor.run_extraction(
                export_json=self.json_var.get(),
                export_csv=self.csv_var.get()
            )
            
            # Show results
            result_text = "Extraction completed!\n\nGenerated files:\n"
            for format_type, path in results.items():
                if path and Path(path).exists():
                    result_text += f"• {format_type.upper()}: {Path(path).name}\n"
            
            messagebox.showinfo("Success", result_text)
            self.status_var.set("Extraction completed successfully")
            
        except Exception as e:
            error_msg = f"Error during extraction: {e}"
            messagebox.showerror("Error", error_msg)
            self.status_var.set("Extraction failed")
            print(f"Detailed error: {e}")
            import traceback
            traceback.print_exc()

def main():
    """Main function"""
    print("Starting Simple Metadata Extractor GUI...")
    print("=" * 40)
    
    try:
        root = tk.Tk()
        app = SimpleMetadataGUI(root)
        print("GUI started successfully")
        root.mainloop()
    except Exception as e:
        print(f"Error starting GUI: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
