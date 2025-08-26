#!/usr/bin/env python3
"""
GUI version of the Metadata Extractor
Provides a simple graphical interface for metadata extraction
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from pathlib import Path
import sys
import os

# Add the current directory to the path to import our metadata extractor
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from metadata_extractor import MetadataExtractor
except ImportError as e:
    print(f"Error importing metadata_extractor: {e}")
    import tkinter.messagebox as messagebox
    messagebox.showerror("Import Error", f"Could not import metadata_extractor module: {e}")
    sys.exit(1)


class MetadataExtractorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Metadata Extractor Tool")
        self.root.geometry("800x600")
        
        # Variables
        self.input_dir = tk.StringVar(value="input_files")
        self.output_dir = tk.StringVar(value="output")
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
        title_label = ttk.Label(main_frame, text="Metadata Extractor Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input directory section
        ttk.Label(main_frame, text="Input Directory:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.input_dir, width=50).grid(row=1, column=1, 
                                                                         sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_input_dir).grid(row=1, column=2, pady=5)
        
        # Output directory section
        ttk.Label(main_frame, text="Output Directory:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_dir, width=50).grid(row=2, column=1, 
                                                                          sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        ttk.Button(main_frame, text="Browse", 
                  command=self.browse_output_dir).grid(row=2, column=2, pady=5)
        
        # Export options
        export_frame = ttk.LabelFrame(main_frame, text="Export Options", padding="10")
        export_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Checkbutton(export_frame, text="Export to JSON", 
                       variable=self.export_json).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(export_frame, text="Export to CSV", 
                       variable=self.export_csv).grid(row=0, column=1, sticky=tk.W)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=20)
        
        self.extract_button = ttk.Button(button_frame, text="Start Extraction", 
                                        command=self.start_extraction)
        self.extract_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Clear Log", 
                  command=self.clear_log).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Open Output Folder", 
                  command=self.open_output_folder).pack(side=tk.LEFT, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Log area
        log_frame = ttk.LabelFrame(main_frame, text="Log Output", padding="5")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status bar
        self.status_label = ttk.Label(main_frame, text="Ready", relief=tk.SUNKEN)
        self.status_label.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def browse_input_dir(self):
        """Browse for input directory"""
        directory = filedialog.askdirectory(title="Select Input Directory")
        if directory:
            self.input_dir.set(directory)
    
    def browse_output_dir(self):
        """Browse for output directory"""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_dir.set(directory)
    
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
    
    def update_status(self, message):
        """Update status bar"""
        self.status_label.config(text=message)
    
    def start_extraction(self):
        """Start the metadata extraction process in a separate thread"""
        if not Path(self.input_dir.get()).exists():
            messagebox.showerror("Error", "Input directory does not exist!")
            return
        
        if not self.export_json.get() and not self.export_csv.get():
            messagebox.showerror("Error", "Please select at least one export format!")
            return
        
        # Disable the extract button and start progress bar
        self.extract_button.config(state='disabled')
        self.progress.start()
        self.update_status("Extracting metadata...")
        
        # Run extraction in separate thread to prevent GUI freezing
        extraction_thread = threading.Thread(target=self.run_extraction)
        extraction_thread.daemon = True
        extraction_thread.start()
    
    def run_extraction(self):
        """Run the actual extraction process"""
        try:
            self.log_message("Starting metadata extraction...")
            
            # Create extractor
            extractor = MetadataExtractor(
                input_directory=self.input_dir.get(),
                output_directory=self.output_dir.get()
            )
            
            # Custom logging to GUI
            class GUILogHandler:
                def __init__(self, gui):
                    self.gui = gui
                
                def write(self, message):
                    if message.strip():
                        self.gui.log_message(message.strip())
                
                def flush(self):
                    pass
            
            # Redirect logging to GUI (simplified approach)
            self.log_message(f"Processing files in: {self.input_dir.get()}")
            
            # Run extraction
            results = extractor.run_extraction(
                export_json=self.export_json.get(),
                export_csv=self.export_csv.get()
            )
            
            # Show results
            self.log_message("Extraction completed successfully!")
            for format_type, path in results.items():
                self.log_message(f"Generated {format_type.upper()}: {path}")
            
            # Show completion dialog
            self.root.after(0, lambda: messagebox.showinfo("Success", 
                                                          "Metadata extraction completed successfully!"))
            
        except Exception as e:
            error_msg = f"Error during extraction: {str(e)}"
            self.log_message(error_msg)
            self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
        
        finally:
            # Re-enable controls
            self.root.after(0, self.extraction_finished)
    
    def extraction_finished(self):
        """Called when extraction is finished"""
        self.progress.stop()
        self.extract_button.config(state='normal')
        self.update_status("Ready")


def main():
    """Main function to run the GUI"""
    try:
        root = tk.Tk()
        app = MetadataExtractorGUI(root)
        root.mainloop()
    except Exception as e:
        print(f"Error starting GUI: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
