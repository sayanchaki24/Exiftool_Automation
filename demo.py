#!/usr/bin/env python3
"""
Simple demo script to show how to use the metadata extractor
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    print("Metadata Extractor Demo")
    print("=" * 30)
    
    try:
        from metadata_extractor import MetadataExtractor
        
        # Create extractor instance
        extractor = MetadataExtractor(
            input_directory="input_files",
            output_directory="output"
        )
        
        print("Starting metadata extraction...")
        
        # Run extraction
        results = extractor.run_extraction(
            export_json=True,
            export_csv=True
        )
        
        print("\nExtraction completed successfully!")
        print("\nGenerated files:")
        
        for format_type, file_path in results.items():
            if file_path and Path(file_path).exists():
                file_size = Path(file_path).stat().st_size
                print(f"  {format_type.upper()}: {file_path} ({file_size} bytes)")
            else:
                print(f"  {format_type.upper()}: Not generated")
        
        print(f"\nCheck the 'output' directory for all generated files.")
        
    except ImportError as e:
        print(f"Error: Missing required module - {e}")
        print("Please install required packages: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error during extraction: {e}")

if __name__ == "__main__":
    main()
