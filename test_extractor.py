#!/usr/bin/env python3
"""
Test script for the Metadata Extractor Tool
Runs basic tests to ensure everything is working correctly
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        from metadata_extractor import MetadataExtractor
        print("✓ Main metadata extractor imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import metadata extractor: {e}")
        return False
    
    # Test optional dependencies
    optional_deps = [
        ("PIL", "Pillow"),
        ("exifread", "ExifRead"), 
        ("mutagen", "Mutagen"),
        ("hachoir.parser", "Hachoir"),
        ("magic", "Python-magic"),
        ("pandas", "Pandas")
    ]
    
    for module, name in optional_deps:
        try:
            __import__(module)
            print(f"✓ {name} available")
        except ImportError:
            print(f"⚠ {name} not available")
    
    return True

def test_basic_functionality():
    """Test basic functionality with sample file"""
    print("\nTesting basic functionality...")
    
    try:
        from metadata_extractor import MetadataExtractor
        
        # Create extractor
        extractor = MetadataExtractor("input_files", "test_output")
        
        # Check if input directory exists
        input_path = Path("input_files")
        if not input_path.exists():
            print("✗ Input directory doesn't exist")
            return False
        
        # Create a test file if it doesn't exist
        test_file = input_path / "test.txt"
        if not test_file.exists():
            test_file.write_text("This is a test file for metadata extraction.")
        
        print("✓ Test setup completed")
        
        # Test metadata extraction on a single file
        metadata = extractor.extract_file_metadata(test_file)
        
        if metadata and 'filename' in metadata:
            print("✓ Metadata extraction working")
            print(f"  - Extracted {len(metadata)} metadata fields")
            return True
        else:
            print("✗ Metadata extraction failed")
            return False
            
    except Exception as e:
        print(f"✗ Basic functionality test failed: {e}")
        return False

def test_export_functionality():
    """Test export functionality"""
    print("\nTesting export functionality...")
    
    try:
        from metadata_extractor import MetadataExtractor
        
        extractor = MetadataExtractor("input_files", "test_output")
        
        # Create sample metadata
        sample_metadata = [
            {
                'filename': 'test.txt',
                'file_size': 1024,
                'file_extension': '.txt',
                'test_field': 'test_value'
            }
        ]
        
        # Test JSON export
        json_path = extractor.export_to_json(sample_metadata, "test_export.json")
        if json_path and Path(json_path).exists():
            print("✓ JSON export working")
        else:
            print("✗ JSON export failed")
        
        # Test CSV export
        csv_path = extractor.export_to_csv(sample_metadata, "test_export.csv")
        if csv_path and Path(csv_path).exists():
            print("✓ CSV export working")
        else:
            print("✗ CSV export failed")
        
        return True
        
    except Exception as e:
        print(f"✗ Export functionality test failed: {e}")
        return False

def run_full_test():
    """Run a complete extraction test"""
    print("\nRunning full extraction test...")
    
    try:
        from metadata_extractor import MetadataExtractor
        
        extractor = MetadataExtractor("input_files", "test_output")
        results = extractor.run_extraction()
        
        if results:
            print("✓ Full extraction test completed")
            print("Generated files:")
            for format_type, path in results.items():
                if path and Path(path).exists():
                    print(f"  ✓ {format_type}: {path}")
                else:
                    print(f"  ✗ {format_type}: Failed to create")
            return True
        else:
            print("✗ Full extraction test failed")
            return False
            
    except Exception as e:
        print(f"✗ Full extraction test failed: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 50)
    print("METADATA EXTRACTOR TOOL - TEST SUITE")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Basic Functionality Test", test_basic_functionality),
        ("Export Functionality Test", test_export_functionality),
        ("Full Extraction Test", run_full_test)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}")
        print("-" * len(test_name))
        
        if test_func():
            passed += 1
        
    print("\n" + "=" * 50)
    print(f"TEST RESULTS: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The tool is ready to use.")
    else:
        print("⚠ Some tests failed. Check the output above for details.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
