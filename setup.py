#!/usr/bin/env python3
"""
Setup script for the Metadata Extractor Tool
Installs dependencies and sets up the environment
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 6):
        print("❌ Python 3.6 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    else:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
        return True

def install_requirements():
    """Install required packages"""
    print("\n🔧 Installing required packages...")
    
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("❌ requirements.txt file not found")
        return False
    
    try:
        # Install packages
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = ["input_files", "output"]
    
    for dir_name in directories:
        dir_path = Path(dir_name)
        if not dir_path.exists():
            dir_path.mkdir()
            print(f"✅ Created directory: {dir_name}")
        else:
            print(f"ℹ️  Directory already exists: {dir_name}")

def test_installation():
    """Test if everything is working"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test imports
        import pandas
        import exifread
        import mutagen
        from PIL import Image
        print("✅ All required packages imported successfully")
        
        # Test main module
        from metadata_extractor import MetadataExtractor
        print("✅ Metadata extractor module loaded successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("=" * 50)
    print("   METADATA EXTRACTOR TOOL - SETUP")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        input("\nPress Enter to exit...")
        return
    
    # Install requirements
    if not install_requirements():
        input("\nPress Enter to exit...")
        return
    
    # Create directories
    create_directories()
    
    # Test installation
    if test_installation():
        print("\n" + "=" * 50)
        print("🎉 Setup completed successfully!")
        print("\nYou can now use the metadata extractor tool:")
        print("  • Command line: python metadata_extractor.py")
        print("  • GUI version: python metadata_extractor_gui.py")
        print("  • Demo: python demo.py")
        print("\nPlace your files in the 'input_files' directory and run the tool.")
        print("=" * 50)
    else:
        print("\n❌ Setup incomplete. Please check the errors above.")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
