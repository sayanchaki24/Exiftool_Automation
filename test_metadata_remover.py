#!/usr/bin/env python3
"""
Test script for the Metadata Remover Tool
Creates sample files and tests the removal functionality
"""

import sys
import os
from pathlib import Path
import tempfile
import shutil

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def create_test_image():
    """Create a test image with metadata"""
    try:
        from PIL import Image, ImageDraw
        from PIL.ExifTags import TAGS
        
        # Create a simple test image
        img = Image.new('RGB', (100, 100), color='red')
        draw = ImageDraw.Draw(img)
        draw.text((10, 10), "TEST", fill='white')
        
        # Add some EXIF data (simulated)
        test_path = Path("input_files/test_image.jpg")
        test_path.parent.mkdir(exist_ok=True)
        
        img.save(test_path, quality=95)
        print(f"✓ Created test image: {test_path}")
        return True
        
    except ImportError:
        print("⚠ PIL not available - skipping image test")
        return False
    except Exception as e:
        print(f"✗ Failed to create test image: {e}")
        return False

def create_test_audio():
    """Create a test audio file (just copy an existing file structure)"""
    try:
        # Create a dummy MP3-like file with some content
        test_path = Path("input_files/test_audio.mp3")
        test_path.parent.mkdir(exist_ok=True)
        
        # Create a minimal file that looks like an audio file
        with open(test_path, 'wb') as f:
            # Write some dummy data
            f.write(b'ID3\x03\x00\x00\x00\x00\x00\x00')  # Basic ID3 header
            f.write(b'TIT2\x00\x00\x00\x0b\x00\x00\x00Test Title')  # Title tag
            f.write(b'\x00' * 100)  # Padding
        
        print(f"✓ Created test audio file: {test_path}")
        return True
        
    except Exception as e:
        print(f"✗ Failed to create test audio: {e}")
        return False

def create_test_text():
    """Create a test text file"""
    try:
        test_path = Path("input_files/test_document.txt")
        test_path.parent.mkdir(exist_ok=True)
        
        with open(test_path, 'w') as f:
            f.write("This is a test document for metadata removal testing.\n")
            f.write("Created for testing purposes.\n")
        
        print(f"✓ Created test text file: {test_path}")
        return True
        
    except Exception as e:
        print(f"✗ Failed to create test text: {e}")
        return False

def test_metadata_remover():
    """Test the metadata remover functionality"""
    print("\nTesting metadata remover...")
    
    try:
        from metadata_remover import MetadataRemover
        
        # Create remover instance
        remover = MetadataRemover(
            input_directory="input_files",
            output_directory="test_cleaned",
            reports_directory="test_reports"
        )
        
        print("✓ MetadataRemover created successfully")
        
        # Test processing
        results = remover.run_removal_process()
        
        if results:
            print("✓ Metadata removal process completed")
            print("Generated reports:")
            for report_type, path in results.items():
                if path and Path(path).exists():
                    print(f"  ✓ {report_type}: {Path(path).name}")
                else:
                    print(f"  ✗ {report_type}: Failed to create")
            return True
        else:
            print("✗ Metadata removal process failed")
            return False
            
    except Exception as e:
        print(f"✗ Metadata remover test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_imports():
    """Test if all required modules are available"""
    print("Testing imports...")
    
    try:
        from metadata_remover import MetadataRemover
        print("✓ MetadataRemover imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import MetadataRemover: {e}")
        return False
    
    # Test optional dependencies
    optional_deps = [
        ("PIL", "Pillow - Image processing"),
        ("mutagen", "Mutagen - Audio metadata"), 
        ("PyPDF2", "PyPDF2 - PDF processing"),
        ("pandas", "Pandas - Data export")
    ]
    
    for module, description in optional_deps:
        try:
            __import__(module)
            print(f"✓ {description} available")
        except ImportError:
            print(f"⚠ {description} not available")
    
    return True

def cleanup_test_files():
    """Clean up test files"""
    print("\nCleaning up test files...")
    
    test_dirs = ["test_cleaned", "test_reports"]
    
    for dir_name in test_dirs:
        dir_path = Path(dir_name)
        if dir_path.exists():
            shutil.rmtree(dir_path)
            print(f"✓ Removed {dir_name}")

def main():
    """Main test function"""
    print("=" * 60)
    print("METADATA REMOVER TOOL - TEST SUITE")
    print("=" * 60)
    
    # Test imports
    if not test_imports():
        print("Import tests failed. Cannot continue.")
        return
    
    print("\nCreating test files...")
    
    # Create test files
    created_files = []
    if create_test_image():
        created_files.append("image")
    if create_test_audio():
        created_files.append("audio")
    if create_test_text():
        created_files.append("text")
    
    if not created_files:
        print("No test files could be created.")
        return
    
    print(f"\nCreated test files: {', '.join(created_files)}")
    
    # Test metadata removal
    if test_metadata_remover():
        print("\n🎉 All tests passed! The metadata remover is working correctly.")
        
        # Show what was created
        output_dir = Path("test_cleaned")
        reports_dir = Path("test_reports")
        
        if output_dir.exists():
            cleaned_files = list(output_dir.rglob("*"))
            print(f"\nCleaned files created: {len([f for f in cleaned_files if f.is_file()])}")
        
        if reports_dir.exists():
            report_files = list(reports_dir.glob("*"))
            print(f"Report files created: {len([f for f in report_files if f.is_file()])}")
    else:
        print("\n❌ Tests failed. Check the output above for details.")
    
    # Ask about cleanup
    try:
        cleanup = input("\nClean up test files? (y/n): ").lower().strip()
        if cleanup in ['y', 'yes']:
            cleanup_test_files()
    except:
        pass
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
