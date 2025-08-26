# Metadata Automation Tool Suite

A comprehensive Python toolkit for metadata extraction and removal from various file types, with export capabilities to CSV and JSON formats. This suite includes tools for both analyzing metadata content and removing it for privacy protection.

## 🛠️ Tool Suite Overview

### 📊 **Metadata Extractor**
- Extract and analyze metadata from files
- Export detailed information to CSV/JSON
- Comprehensive reporting and logging
- Perfect for forensics, analysis, and documentation

### 🔒 **Metadata Remover** 
- Remove metadata for privacy protection
- Safe processing (preserves originals)
- Detailed removal reports
- Perfect for sharing files publicly or compliance

## 🚀 Key Features

### **Multi-format Support**
- **Images**: JPEG, PNG, TIFF, BMP, GIF, WebP, RAW formats
- **Audio**: MP3, WAV, FLAC, OGG, AAC, M4A, WMA
- **Video**: MP4, AVI, MKV, MOV, WMV, FLV, WebM
- **Documents**: PDF, DOC, DOCX, XLS, XLSX, PPT, PPTX

### **Dual Functionality**
- **Extraction Mode**: Analyze and export metadata information
- **Removal Mode**: Strip metadata while preserving file content
- **Batch Processing**: Handle entire directories automatically
- **GUI & CLI**: Both graphical and command-line interfaces

### **Advanced Features**
- **Multiple Export Formats**: CSV, JSON, and summary reports
- **Comprehensive Logging**: Detailed processing information
- **Error Handling**: Robust processing with detailed error reporting
- **Safety First**: Original files never modified in removal mode

## 📁 Directory Structure

```
Exiftool_Automation/
├── input_files/                    # Place your files here for processing
├── output/                         # Metadata extraction reports
├── cleaned_files/                  # Cleaned files (metadata removed)
├── removal_reports/                # Metadata removal reports
│
├── EXTRACTION TOOLS:
├── metadata_extractor.py           # Main extraction script (CLI)
├── metadata_extractor_gui.py       # GUI version for extraction
├── simple_gui.py                   # Simplified GUI interface
├── run_extractor.bat              # Windows launcher for extraction
├── run_gui.bat                    # GUI extraction launcher
├── run_simple_gui.bat             # Simple GUI launcher
│
├── REMOVAL TOOLS:
├── metadata_remover.py             # Main removal script (CLI)
├── metadata_remover_gui.py         # GUI version for removal
├── run_metadata_remover.bat       # Windows launcher for removal
├── run_remover_gui.bat            # GUI removal launcher
│
├── UTILITIES & SETUP:
├── setup.py                       # Automated setup script
├── config.ini                     # Configuration file
├── requirements.txt               # Python dependencies
├── test_extractor.py              # Extraction test suite
├── test_metadata_remover.py       # Removal test suite
├── demo.py                        # Extraction demo
├── demo_remover.py                # Removal demo
└── README.md                      # This comprehensive guide
```

## 🛠️ Installation & Setup

### Quick Installation:
1. **Run the automated setup**:
   ```bash
   python setup.py
   ```
   This will automatically install all dependencies and set up directories.

### Manual Installation:
1. **Install Python 3.6+** (if not already installed)
2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```
   Or manually:
   ```bash
   pip install exifread Pillow pandas mutagen hachoir python-magic-bin PyPDF2
   ```

### Verify Installation:
```bash
python test_extractor.py        # Test extraction functionality
python test_metadata_remover.py # Test removal functionality
```

## 🎯 Usage Guide

### 📊 **METADATA EXTRACTION**

#### GUI Method (Recommended):
1. **Launch GUI**: Double-click `run_gui.bat` or `run_simple_gui.bat`
2. **Select directories**: Choose input and output folders
3. **Choose formats**: Select JSON and/or CSV export
4. **Start extraction**: Click the extraction button
5. **Review results**: Check generated reports

#### Command Line Method:
```bash
# Basic extraction
python metadata_extractor.py

# Custom directories
python metadata_extractor.py --input "C:\MyFiles" --output "C:\Reports"

# Skip specific exports
python metadata_extractor.py --no-json  # Skip JSON
python metadata_extractor.py --no-csv   # Skip CSV
```

#### Demo & Testing:
```bash
python demo.py              # Run extraction demo
python test_extractor.py    # Test extraction functionality
```

---

### 🔒 **METADATA REMOVAL**

#### GUI Method (Recommended):
1. **Launch GUI**: Double-click `run_remover_gui.bat`
2. **Select directories**: 
   - Input: Files to clean
   - Output: Where cleaned files go
   - Reports: Where removal reports go
3. **Confirm operation**: Review safety warnings
4. **Start removal**: Process files safely
5. **Review results**: Check cleaned files and reports

#### Command Line Method:
```bash
# Basic removal
python metadata_remover.py

# Custom directories
python metadata_remover.py --input "C:\FilesToClean" --output "C:\CleanedFiles" --reports "C:\Reports"

# Skip specific reports
python metadata_remover.py --no-json  # Skip JSON report
python metadata_remover.py --no-csv   # Skip CSV report
```

#### Demo & Testing:
```bash
python demo_remover.py              # Run removal demo
python test_metadata_remover.py     # Test removal functionality
```

---

### 🖥️ **WINDOWS BATCH FILES**

For easy execution on Windows:

**Extraction:**
- `run_extractor.bat` - Command-line extraction
- `run_gui.bat` - Full-featured GUI
- `run_simple_gui.bat` - Simplified GUI

**Removal:**
- `run_metadata_remover.bat` - Command-line removal
- `run_remover_gui.bat` - GUI removal interface

## 📊 Output Files & Reports

### **Metadata Extraction Outputs:**

#### Generated Files:
1. **`metadata_export_YYYYMMDD_HHMMSS.json`** - Complete metadata in JSON format
2. **`metadata_export_YYYYMMDD_HHMMSS.csv`** - Tabular metadata in CSV format  
3. **`extraction_summary.txt`** - Summary report of extraction process
4. **`extraction.log`** - Detailed processing log

#### What's Extracted:
- **Images**: EXIF data, camera settings, GPS coordinates, timestamps
- **Audio**: ID3 tags, artist info, album details, technical properties
- **Video**: Codec information, duration, resolution, metadata
- **Documents**: Document properties, author info, creation dates
- **All Files**: File system metadata, MIME types, size information

---

### **Metadata Removal Outputs:**

#### Generated Files:
1. **`metadata_removal_report_YYYYMMDD_HHMMSS.json`** - Complete removal report
2. **`metadata_removal_report_YYYYMMDD_HHMMSS.csv`** - Tabular removal data
3. **`removal_summary.txt`** - Human-readable summary
4. **`metadata_removal.log`** - Detailed processing log

#### What's Removed:
- **Images**: EXIF data (camera info, GPS, timestamps, settings)
- **Audio**: ID3 tags (artist, album, comments, embedded artwork)
- **PDF**: Document metadata (author, title, creation info)
- **Safety**: Original files preserved, cleaned versions saved separately

## ⚙️ Configuration

### **Config File (`config.ini`)**:
Customize the tools by editing `config.ini`:

- **File Extensions**: Add/remove supported formats
- **Extraction Methods**: Enable/disable specific libraries
- **Output Options**: Configure export formats
- **Processing Limits**: Set file size limits
- **Logging Levels**: Adjust verbosity

### **Example Configuration**:
```ini
[FILE_TYPES]
image_extensions = .jpg, .jpeg, .png, .tiff, .raw, .cr2

[EXTRACTION_OPTIONS]
use_pil = true
use_exifread = true
calculate_hashes = false
max_file_size_mb = 100

[OUTPUT_OPTIONS]
export_json = true
export_csv = true
include_errors = true
```

## 💻 Command Line Reference

### **Metadata Extractor Options:**
```bash
usage: metadata_extractor.py [-h] [--input INPUT] [--output OUTPUT] [--no-json] [--no-csv]

Extract metadata from files and export to CSV/JSON

optional arguments:
  -h, --help            show this help message and exit
  --input INPUT, -i INPUT
                        Input directory containing files to process
  --output OUTPUT, -o OUTPUT
                        Output directory for results
  --no-json             Skip JSON export
  --no-csv              Skip CSV export
```

### **Metadata Remover Options:**
```bash
usage: metadata_remover.py [-h] [--input INPUT] [--output OUTPUT] 
                           [--reports REPORTS] [--no-json] [--no-csv]

Remove metadata from files and export removal reports

optional arguments:
  -h, --help            show this help message and exit
  --input INPUT, -i INPUT
                        Input directory containing files to clean
  --output OUTPUT, -o OUTPUT  
                        Output directory for cleaned files
  --reports REPORTS, -r REPORTS
                        Directory for removal reports
  --no-json             Skip JSON report export
  --no-csv              Skip CSV report export
```

## 🔧 Advanced Features

### **Supported File Types & Capabilities:**

| File Type | Extensions | Extraction | Removal | Notes |
|-----------|------------|------------|---------|-------|
| **Images** | .jpg, .png, .tiff, .bmp, .gif, .webp, .raw | ✅ EXIF, dimensions | ✅ EXIF removal | GPS, camera settings |
| **Audio** | .mp3, .wav, .flac, .ogg, .aac, .m4a | ✅ ID3, properties | ✅ Tag removal | Artist, album, artwork |
| **Video** | .mp4, .avi, .mkv, .mov, .wmv | ✅ Codec, duration | ⚠️ Copy only | Limited removal support |
| **PDF** | .pdf | ✅ Properties | ✅ Metadata removal | Author, title, dates |
| **Documents** | .doc, .docx, .xls, .xlsx, .ppt | ✅ Properties | ⚠️ Copy only | Office metadata |
| **Other** | All formats | ✅ File system data | ⚠️ Copy only | Size, dates, MIME type |

### **Processing Libraries Used:**

- **PIL/Pillow**: Image processing and EXIF extraction
- **ExifRead**: Advanced EXIF data extraction  
- **Mutagen**: Audio metadata handling
- **Hachoir**: Universal metadata extraction
- **PyPDF2**: PDF metadata processing
- **Python-magic**: File type detection
- **Pandas**: Data export and CSV generation

### **Safety & Privacy Features:**

#### **Extraction Mode:**
- ✅ Read-only operations (files never modified)
- ✅ Comprehensive error handling
- ✅ Detailed logging of all operations
- ✅ Multiple extraction methods for thoroughness

#### **Removal Mode:**
- ✅ Original files NEVER modified
- ✅ Cleaned files saved to separate directory
- ✅ Detailed removal reports
- ✅ Verification of metadata removal
- ✅ Safe processing with rollback capability

## 🛠️ Dependencies & Requirements

### **System Requirements:**
- **Python 3.6+** (3.8+ recommended)
- **Windows, macOS, or Linux**
- **Available disk space** for output files
- **Read permissions** for input files
- **Write permissions** for output directories

### **Python Dependencies:**
```bash
# Core dependencies
exifread>=3.0.0      # EXIF data extraction
Pillow>=9.0.0        # Image processing
pandas>=1.3.0        # Data export and CSV handling
mutagen>=1.45.0      # Audio metadata processing
hachoir>=3.1.0       # Universal metadata extraction
python-magic-bin>=0.4.14  # File type detection
PyPDF2>=3.0.0        # PDF metadata processing

# All included in requirements.txt
```

### **Optional Enhancements:**
```bash
# For Excel export (uncomment in requirements.txt if needed)
openpyxl>=3.0.0

# Alternative EXIF library (advanced users)
pyexiv2>=2.8.0
```

## 🧪 Testing & Troubleshooting

### **Run Test Suites:**
```bash
# Test extraction functionality
python test_extractor.py

# Test removal functionality  
python test_metadata_remover.py

# Run demos to see examples
python demo.py              # Extraction demo
python demo_remover.py      # Removal demo
```

### **Common Issues & Solutions:**

#### **1. Import/Module Errors:**
```bash
# Error: "Module not found"
# Solution: Install dependencies
pip install -r requirements.txt

# Or run setup script
python setup.py
```

#### **2. Permission Denied:**
```bash
# Error: Cannot read/write files
# Solutions:
# - Check file permissions
# - Close files in other applications
# - Run as administrator (Windows)
# - Use sudo (Linux/macOS) if necessary
```

#### **3. GUI Won't Start:**
```bash
# Error: tkinter issues
# Solution: Ensure tkinter is installed
# Usually included with Python, but may need:
sudo apt-get install python3-tk  # Ubuntu/Debian
```

#### **4. No Files Processed:**
```bash
# Check:
# - Files exist in input directory
# - File extensions are supported  
# - Files aren't corrupted
# - Check log files for specific errors
```

#### **5. Incomplete Metadata Removal:**
```bash
# Some metadata may remain because:
# - File format limitations
# - Embedded metadata in proprietary formats
# - Need specialized tools for complete removal
# - Verify with external metadata analysis tools
```

### **Performance Optimization:**

#### **For Large File Collections:**
- Process files in smaller batches
- Ensure sufficient disk space (2x input size)
- Close unnecessary applications
- Use SSD storage for better performance

#### **Memory Considerations:**
- Large image files may require more RAM
- Video files are processed more slowly
- Monitor system resources during batch processing

### **Verification & Validation:**

#### **After Extraction:**
```bash
# Verify reports were generated
ls output/                    # Check extraction reports
ls removal_reports/          # Check removal reports

# Validate data integrity
python -c "import pandas as pd; print(pd.read_csv('output/metadata_export_*.csv').info())"
```

#### **After Removal:**
```bash
# Verify cleaned files exist
ls cleaned_files/

# Check removal effectiveness with external tools
exiftool cleaned_files/image.jpg    # Should show minimal metadata
```

## 🔒 Privacy & Security Considerations

### **Metadata Extraction - What to Know:**
- ⚠️ **Extracted metadata may contain sensitive information**:
  - GPS coordinates (location data)
  - Camera serial numbers and owner information
  - Software used and system details
  - Timestamps revealing activity patterns
  - User comments and copyright information

- ✅ **Safe Practices**:
  - Review extracted data before sharing
  - Redact sensitive information from reports
  - Store extraction reports securely
  - Be aware of privacy implications

### **Metadata Removal - Privacy Protection:**
- ✅ **Privacy Benefits**:
  - Removes GPS coordinates from photos
  - Strips identifying information from documents
  - Removes camera and device information
  - Eliminates user comments and annotations
  - Protects against forensic analysis

- ⚠️ **Important Limitations**:
  - Some metadata may be embedded deeply in file structures
  - Proprietary formats may retain hidden metadata
  - File system metadata (creation dates) may still exist
  - Complete anonymization may require additional tools

### **Best Practices for Privacy:**

#### **Before Sharing Files:**
1. **Extract metadata first** to see what information exists
2. **Use removal tool** to clean files
3. **Verify removal** with external tools if needed
4. **Test with sample files** before processing important documents

#### **For Maximum Privacy:**
1. **Use multiple tools** for verification
2. **Consider file format conversion** (may remove more metadata)
3. **Check file system timestamps** and modify if necessary
4. **Use specialized privacy tools** for sensitive applications

### **Compliance & Legal Considerations:**
- **GDPR Compliance**: Removing personal data from files
- **HIPAA Compliance**: Sanitizing medical documents
- **Corporate Policy**: Following data handling procedures
- **Journalism**: Protecting source identity in documents
- **Law Enforcement**: Evidence handling and chain of custody

## 🆚 Comparison with Other Tools

### **vs. ExifTool:**
| Feature | This Suite | ExifTool |
|---------|------------|----------|
| **Ease of Use** | 🟢 GUI + Simple scripts | 🟡 Command-line expertise required |
| **Batch Processing** | 🟢 Built-in with GUI | 🟡 Requires scripting knowledge |
| **Report Generation** | 🟢 Automatic CSV/JSON | 🟡 Manual output redirection |
| **Safety (Removal)** | 🟢 Always preserves originals | 🟡 Can overwrite files |
| **Learning Curve** | 🟢 Beginner-friendly | 🟡 Moderate to steep |
| **Audio Support** | 🟢 ID3 tag handling | 🟢 Comprehensive audio support |
| **Format Coverage** | 🟡 Good coverage | 🟢 Extensive format support |
| **Customization** | 🟡 Config file options | 🟢 Highly customizable |

### **vs. Online Tools:**
| Feature | This Suite | Online Tools |
|---------|------------|--------------|
| **Privacy** | 🟢 Local processing only | 🔴 Files uploaded to servers |
| **Batch Processing** | 🟢 Unlimited files | 🟡 Usually limited |
| **Cost** | 🟢 Free and open | 🟡 Often paid/limited |
| **Reliability** | 🟢 Works offline | 🟡 Requires internet |
| **Control** | 🟢 Full control over process | 🟡 Limited options |
| **Security** | 🟢 No data transmission | 🔴 Potential data exposure |

### **vs. Manual Methods:**
| Feature | This Suite | Manual Tools |
|---------|------------|--------------|
| **Speed** | 🟢 Automated batch processing | 🔴 One file at a time |
| **Consistency** | 🟢 Standardized process | 🟡 Varies by operator |
| **Documentation** | 🟢 Automatic reporting | 🔴 Manual record keeping |
| **Error Rate** | 🟢 Consistent results | 🟡 Human error prone |
| **Scalability** | 🟢 Handles thousands of files | 🔴 Limited by time/effort |

## 🎓 Use Cases & Applications

### **Digital Forensics:**
- **Evidence Analysis**: Extract metadata for investigation
- **Timeline Creation**: Use timestamps for case reconstruction
- **Device Identification**: Identify cameras, phones, software used
- **Location Tracking**: GPS coordinates from images and documents

### **Privacy Protection:**
- **Social Media Sharing**: Remove location data from photos
- **Document Publishing**: Clean files before public release
- **Whistleblowing**: Remove identifying information from documents
- **Personal Privacy**: Protect location and device information

### **Content Management:**
- **Asset Organization**: Catalog media files by metadata
- **Rights Management**: Track copyright and ownership information
- **Quality Control**: Identify camera settings and technical details
- **Archive Management**: Preserve metadata for historical records

### **Legal & Compliance:**
- **eDiscovery**: Extract metadata for legal proceedings
- **Privacy Compliance**: Remove personal data per regulations
- **Evidence Preparation**: Clean files while preserving chain of custody
- **Audit Trails**: Document metadata handling procedures

### **Research & Analysis:**
- **Photo Analysis**: Study camera usage patterns and settings
- **Document Analysis**: Research creation tools and workflows
- **Trend Analysis**: Analyze metadata patterns across collections
- **Technical Research**: Study file format evolution and usage

## 📚 Additional Resources

### **Documentation:**
- **Configuration Guide**: Edit `config.ini` for customization
- **Test Results**: Run test suites to verify functionality  
- **Demo Scripts**: Use `demo.py` and `demo_remover.py` for examples
- **Log Files**: Check processing logs for detailed information

### **External Tools for Verification:**
- **ExifTool**: Command-line metadata analysis
- **MediaInfo**: Technical media file information
- **File Properties**: OS-native metadata viewers
- **Hex Editors**: Low-level file structure analysis

### **Privacy Resources:**
- **GDPR Guidelines**: European data protection regulation
- **Digital Privacy Guides**: Best practices for metadata handling
- **Forensic Tools**: Professional metadata analysis software
- **Security Auditing**: Verify complete metadata removal

## 🔄 Version History

### **v2.0** - Complete Suite (Current)
- ✅ Added comprehensive metadata removal functionality
- ✅ Dual-mode operation (extraction + removal)
- ✅ Enhanced GUI interfaces for both modes
- ✅ Comprehensive safety features and error handling
- ✅ Advanced reporting and logging capabilities
- ✅ PDF metadata processing support

### **v1.2** - Enhanced Extraction
- ✅ Enhanced error handling and reporting
- ✅ Improved batch processing capabilities
- ✅ Better file format support

### **v1.1** - GUI Addition
- ✅ Added GUI interface and batch processing
- ✅ Simplified user interaction
- ✅ Windows batch file launchers

### **v1.0** - Initial Release  
- ✅ Basic extraction capabilities
- ✅ Command-line interface
- ✅ CSV/JSON export functionality

## 📄 License & Disclaimer

### **License:**
This tool suite is provided as-is for educational, research, and privacy protection purposes.

### **Disclaimer:**
- **No Warranty**: Tools provided without warranty of any kind
- **User Responsibility**: Users responsible for verifying results
- **Privacy Note**: Always test with sample files before processing sensitive data
- **Legal Compliance**: Ensure compliance with local laws and regulations
- **Data Safety**: Always backup important files before processing

### **Recommended Usage:**
- ✅ **Educational purposes**: Learning about metadata and file structures
- ✅ **Privacy protection**: Removing personal information before sharing
- ✅ **Research applications**: Analyzing metadata patterns and trends
- ✅ **Compliance**: Meeting data protection and privacy requirements
- ✅ **Digital forensics**: Investigating file origins and modifications

---

## 🎯 Quick Start Summary

### **For Metadata Extraction:**
1. **Setup**: Run `python setup.py` or install dependencies
2. **Add Files**: Place files in `input_files/` directory  
3. **Extract**: Double-click `run_gui.bat` or use CLI
4. **Results**: Check `output/` for reports and analysis

### **For Metadata Removal:**
1. **Setup**: Ensure all dependencies installed
2. **Add Files**: Place files to clean in `input_files/`
3. **Remove**: Double-click `run_remover_gui.bat` for GUI
4. **Results**: Find cleaned files in `cleaned_files/` and reports in `removal_reports/`

### **For Testing:**
```bash
python demo.py                    # Extraction demo
python demo_remover.py            # Removal demo  
python test_extractor.py          # Test extraction
python test_metadata_remover.py   # Test removal
```

**Ready to protect your privacy and analyze your files! 🚀**
