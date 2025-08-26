#!/usr/bin/env python3
"""
GUI version of the Metadata Remover
Provides a simple graphical interface for metadata removal
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from pathlib import Path
import sys
import os

# Add the current directory to the path to import our metadata remover
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from metadata_remover import MetadataRemover
except ImportError as e:
    print(f"Error importing metadata_remover: {e}")
    import tkinter.messagebox as messagebox
    messagebox.showerror("Import Error", f"Could not import metadata_remover module: {e}")
    sys.exit(1)


class MetadataRemoverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Metadata Remover Tool")
        self.root.geometry("900x700")
        
        # Variables
        self.input_dir = tk.StringVar(value="input_files")
        self.output_dir = tk.StringVar(value="cleaned_files")
        self.reports_dir = tk.StringVar(value="removal_reports")
        self.export_json = tk.BooleanVar(value=True)
        self.export_csv = tk.BooleanVar(value=True)
        
        try:
            self.setup_ui()
        except Exception as e:
            print(f"Error setting up UI: {e}")
            import traceback
            traceback.print_exc()
            messagebox.showerror("UI Error", f"Error setting up interface: {e}")
            sys.exit(1)
        
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Metadata Remover Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Warning message
        warning_frame = ttk.Frame(main_frame)
        warning_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 15))
        
        warning_text = ("⚠️ WARNING: This tool will remove metadata from your files for privacy protection.\n"
                       "Original files will be preserved in the input directory.\n"
                       "Cleaned files will be saved to the output directory.")
        ttk.Label(warning_frame, text=warning_text, foreground="red", 
                 font=("Arial", 9)).pack()
        
        # Input directory section
        ttk.Label(main_frame, text="Input Directory:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.input_dir, width=50).grid(row=2, column=1, 
                                                                         sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_input_dir).grid(row=2, column=2, pady=5)
        
        # Output directory section
        ttk.Label(main_frame, text="Output Directory:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_dir, width=50).grid(row=3, column=1, 
                                                                          sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_output_dir).grid(row=3, column=2, pady=5)
        
        # Reports directory section
        ttk.Label(main_frame, text="Reports Directory:").grid(row=4, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.reports_dir, width=50).grid(row=4, column=1, 
                                                                           sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_reports_dir).grid(row=4, column=2, pady=5)
        
        # Export options
        export_frame = ttk.LabelFrame(main_frame, text="Report Export Options", padding="10")
        export_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Checkbutton(export_frame, text="Export to JSON", 
                       variable=self.export_json).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(export_frame, text="Export to CSV", 
                       variable=self.export_csv).grid(row=0, column=1, sticky=tk.W)
        
        # Supported formats info
        info_frame = ttk.LabelFrame(main_frame, text="Supported Formats", padding="10")
        info_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        formats_text = ("• Images: JPEG, PNG, TIFF, BMP, GIF, WebP (EXIF removal)\n"
                       "• Audio: MP3, WAV, FLAC, OGG, AAC, M4A, WMA (ID3 tag removal)\n"
                       "• Documents: PDF (metadata removal)\n"
                       "• Other formats: Copied without modification")
        ttk.Label(info_frame, text=formats_text, font=("Arial", 9)).pack(anchor=tk.W)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=7, column=0, columnspan=3, pady=20)
        
        self.remove_button = ttk.Button(button_frame, text="Start Metadata Removal", 
                                       command=self.start_removal)
        self.remove_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Clear Log", 
                  command=self.clear_log).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Open Output Folder", 
                  command=self.open_output_folder).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Open Reports Folder", 
                  command=self.open_reports_folder).pack(side=tk.LEFT, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Log area
        log_frame = ttk.LabelFrame(main_frame, text="Processing Log", padding="5")
        log_frame.grid(row=9, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(9, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=12, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status bar
        self.status_label = ttk.Label(main_frame, text="Ready", relief=tk.SUNKEN)
        self.status_label.grid(row=10, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def browse_input_dir(self):
        """Browse for input directory"""
        directory = filedialog.askdirectory(title="Select Input Directory (Files to Clean)")
        if directory:
            self.input_dir.set(directory)
    
    def browse_output_dir(self):
        """Browse for output directory"""
        directory = filedialog.askdirectory(title="Select Output Directory (Cleaned Files)")
        if directory:
            self.output_dir.set(directory)
    
    def browse_reports_dir(self):
        """Browse for reports directory"""
        directory = filedialog.askdirectory(title="Select Reports Directory")
        if directory:
            self.reports_dir.set(directory)
    
    def log_message(self, message):
        """Add message to log area"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def clear_log(self):
        """Clear the log area"""
        self.log_text.delete(1.0, tk.END)
    
    def open_output_folder(self):
        """Open the output folder in file explorer"""
        output_path = Path(self.output_dir.get())
        if output_path.exists():
            os.startfile(str(output_path))  # Windows specific
        else:
            messagebox.showwarning("Warning", "Output directory does not exist yet.")
    
    def open_reports_folder(self):
        """Open the reports folder in file explorer"""
        reports_path = Path(self.reports_dir.get())
        if reports_path.exists():
            os.startfile(str(reports_path))  # Windows specific
        else:
            messagebox.showwarning("Warning", "Reports directory does not exist yet.")
    
    def update_status(self, message):
        """Update status bar"""
        self.status_label.config(text=message)
    
    def start_removal(self):
        """Start the metadata removal process in a separate thread"""
        if not Path(self.input_dir.get()).exists():
            messagebox.showerror("Error", "Input directory does not exist!")
            return
        
        if not self.export_json.get() and not self.export_csv.get():
            result = messagebox.askyesno("Warning", 
                                       "No export formats selected. Continue without generating reports?")
            if not result:
                return
        
        # Confirm action
        confirm_msg = ("This will remove metadata from all supported files in the input directory.\n\n"
                      f"Input: {self.input_dir.get()}\n"
                      f"Output: {self.output_dir.get()}\n\n"
                      "Original files will be preserved. Continue?")
        
        if not messagebox.askyesno("Confirm Metadata Removal", confirm_msg):
            return
        
        # Disable the remove button and start progress bar
        self.remove_button.config(state='disabled')
        self.progress.start()
        self.update_status("Removing metadata...")
        
        # Run removal in separate thread to prevent GUI freezing
        removal_thread = threading.Thread(target=self.run_removal)
        removal_thread.daemon = True
        removal_thread.start()
    
    def run_removal(self):
        """Run the actual metadata removal process"""
        try:
            self.log_message("Starting metadata removal process...")
            self.log_message(f"Input directory: {self.input_dir.get()}")
            self.log_message(f"Output directory: {self.output_dir.get()}")
            self.log_message(f"Reports directory: {self.reports_dir.get()}")
            self.log_message("")
            
            # Create remover
            remover = MetadataRemover(
                input_directory=self.input_dir.get(),
                output_directory=self.output_dir.get(),
                reports_directory=self.reports_dir.get()
            )
            
            self.log_message("Scanning for files...")
            
            # Run removal
            results = remover.run_removal_process(
                export_json=self.export_json.get(),
                export_csv=self.export_csv.get()
            )
            
            # Show results
            self.log_message("")
            self.log_message("Metadata removal completed!")
            self.log_message("")
            self.log_message("SUMMARY:")
            self.log_message(f"  Total files: {remover.removal_stats['total_files']}")
            self.log_message(f"  Successfully cleaned: {remover.removal_stats['successfully_cleaned']}")
            self.log_message(f"  No metadata found: {remover.removal_stats['no_metadata_found']}")
            self.log_message(f"  Failed: {remover.removal_stats['failed_cleaning']}")
            self.log_message(f"  Unsupported formats: {remover.removal_stats['unsupported_format']}")
            self.log_message("")
            self.log_message("Generated files:")
            for format_type, path in results.items():
                self.log_message(f"  {format_type.upper()}: {Path(path).name}")
            
            # Show completion dialog
            success_msg = (f"Metadata removal completed!\n\n"
                          f"Processed {remover.removal_stats['total_files']} files\n"
                          f"Successfully cleaned {remover.removal_stats['successfully_cleaned']} files\n\n"
                          f"Cleaned files: {self.output_dir.get()}\n"
                          f"Reports: {self.reports_dir.get()}")
            
            self.root.after(0, lambda: messagebox.showinfo("Process Complete", success_msg))
            
        except Exception as e:
            error_msg = f"Error during metadata removal: {str(e)}"
            self.log_message(error_msg)
            self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
        
        finally:
            # Re-enable controls
            self.root.after(0, self.removal_finished)
    
    def removal_finished(self):
        """Called when removal is finished"""
        self.progress.stop()
        self.remove_button.config(state='normal')
        self.update_status("Ready")


def main():
    """Main function to run the GUI"""
    try:
        root = tk.Tk()
        app = MetadataRemoverGUI(root)
        root.mainloop()
    except Exception as e:
        print(f"Error starting GUI: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
