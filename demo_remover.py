#!/usr/bin/env python3
"""
Simple demo script for the Metadata Remover Tool
Creates sample files and demonstrates metadata removal
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def create_sample_files():
    """Create sample files for demonstration"""
    print("Creating sample files for demonstration...")
    
    # Create input directory
    input_dir = Path("input_files")
    input_dir.mkdir(exist_ok=True)
    
    # Create a sample text file
    sample_text = input_dir / "sample_document.txt"
    with open(sample_text, 'w') as f:
        f.write("This is a sample document for metadata removal demonstration.\n")
        f.write("Created for testing purposes.\n")
        f.write("File may contain system metadata like creation time, modification time, etc.\n")
    
    print(f"✓ Created: {sample_text}")
    
    # Try to create a sample image
    try:
        from PIL import Image, ImageDraw
        
        img = Image.new('RGB', (200, 100), color='lightblue')
        draw = ImageDraw.Draw(img)
        draw.text((10, 10), "SAMPLE IMAGE", fill='black')
        draw.text((10, 30), "For metadata removal", fill='black')
        draw.text((10, 50), "demonstration", fill='black')
        
        sample_image = input_dir / "sample_image.jpg"
        img.save(sample_image, quality=95)
        print(f"✓ Created: {sample_image}")
        
    except ImportError:
        print("⚠ PIL not available - skipping image creation")

def main():
    """Main demo function"""
    print("=" * 50)
    print("METADATA REMOVER TOOL - DEMO")
    print("=" * 50)
    
    try:
        # Check if the main module can be imported
        from metadata_remover import MetadataRemover
        print("✓ Metadata remover module loaded successfully")
    except ImportError as e:
        print(f"❌ Error importing metadata remover: {e}")
        print("Please ensure all dependencies are installed:")
        print("pip install Pillow pandas mutagen PyPDF2")
        return
    
    # Create sample files
    create_sample_files()
    
    print("\nStarting metadata removal demonstration...")
    
    try:
        # Create remover instance
        remover = MetadataRemover(
            input_directory="input_files",
            output_directory="demo_cleaned",
            reports_directory="demo_reports"
        )
        
        print("✓ Metadata remover initialized")
        
        # Run the removal process
        results = remover.run_removal_process(
            export_json=True,
            export_csv=True
        )
        
        print("\n" + "=" * 50)
        print("DEMO COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        
        print(f"\nProcessing Summary:")
        print(f"  Total files processed: {remover.removal_stats['total_files']}")
        print(f"  Successfully cleaned: {remover.removal_stats['successfully_cleaned']}")
        print(f"  No metadata found: {remover.removal_stats['no_metadata_found']}")
        print(f"  Failed processing: {remover.removal_stats['failed_cleaning']}")
        print(f"  Unsupported formats: {remover.removal_stats['unsupported_format']}")
        
        print(f"\nGenerated Files:")
        for format_type, file_path in results.items():
            if file_path and Path(file_path).exists():
                file_size = Path(file_path).stat().st_size
                print(f"  {format_type.upper()}: {Path(file_path).name} ({file_size} bytes)")
        
        print(f"\nDirectories:")
        print(f"  Original files: input_files/")
        print(f"  Cleaned files: demo_cleaned/")
        print(f"  Reports: demo_reports/")
        
        print(f"\nNext Steps:")
        print(f"  1. Check the demo_cleaned/ folder for processed files")
        print(f"  2. Review the reports in demo_reports/ folder")
        print(f"  3. Compare original and cleaned files")
        print(f"  4. Run the GUI version: python metadata_remover_gui.py")
        
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()
        print("\nPlease check the error above and ensure all dependencies are installed.")

if __name__ == "__main__":
    main()
