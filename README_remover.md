# Metadata Remover Tool

A comprehensive Python tool for removing metadata from various file types to protect privacy and sensitive information. The tool processes files while preserving originals and exports detailed removal reports in CSV and JSON formats.

## 🔒 Privacy Protection Features

- **Complete Metadata Removal**: Strips EXIF data from images, ID3 tags from audio, and document properties from PDFs
- **Safe Processing**: Original files are never modified - cleaned versions are saved separately
- **Comprehensive Reporting**: Detailed logs of what metadata was found and removed
- **Batch Processing**: Handle entire directories of files automatically
- **Multiple Formats**: Supports images, audio files, and PDF documents

## 🚀 Key Features

### Supported File Types:

#### Images (EXIF Removal)
- **JPEG, PNG, TIFF, BMP, GIF, WebP**
- Removes: Camera settings, GPS coordinates, timestamps, device information
- Preserves: Image quality and visual content

#### Audio Files (ID3 Tag Removal)  
- **MP3, WAV, FLAC, OGG, AAC, M4A, WMA**
- Removes: Artist, album, title, genre, comments, embedded artwork
- Preserves: Audio quality and content

#### PDF Documents (Metadata Removal)
- **PDF files**
- Removes: Author, title, subject, creator, producer information
- Preserves: Document content and formatting

### Export Capabilities:
- **JSON Reports** - Complete structured removal data
- **CSV Reports** - Tabular format for analysis
- **Summary Reports** - Human-readable processing summaries
- **Detailed Logs** - Step-by-step processing information

## 📁 Directory Structure

```
Exiftool_Automation/
├── input_files/              # Place files to clean here
├── cleaned_files/            # Cleaned files (metadata removed)
├── removal_reports/          # Processing reports and logs
├── metadata_remover.py       # Main removal script
├── metadata_remover_gui.py   # GUI version
├── test_metadata_remover.py  # Test suite
├── run_metadata_remover.bat  # Windows launcher (CLI)
├── run_remover_gui.bat      # Windows launcher (GUI)
└── README_remover.md        # This documentation
```

## 🛠️ Installation & Setup

### Prerequisites:
- Python 3.6 or higher
- Required packages (install via pip):

```bash
pip install Pillow pandas mutagen PyPDF2
```

### Quick Setup:
1. Place files to clean in the `input_files` directory
2. Run the tool using one of the methods below
3. Find cleaned files in `cleaned_files` directory
4. Check reports in `removal_reports` directory

## 🎯 Usage Options

### Method 1: GUI Interface (Recommended)

**Windows**: Double-click `run_remover_gui.bat`
**Manual**: `python metadata_remover_gui.py`

The GUI provides:
- Easy directory selection
- Real-time progress monitoring
- Detailed processing logs
- One-click folder access
- Safe operation confirmation

### Method 2: Command Line Interface

**Basic usage**:
```bash
python metadata_remover.py
```

**Custom directories**:
```bash
python metadata_remover.py --input "C:\MyFiles" --output "C:\CleanedFiles" --reports "C:\Reports"
```

**Skip specific reports**:
```bash
python metadata_remover.py --no-json  # Skip JSON report
python metadata_remover.py --no-csv   # Skip CSV report
```

### Method 3: Batch Script (Windows)

1. Place files in `input_files` directory
2. Double-click `run_metadata_remover.bat`
3. Check results in `cleaned_files` and `removal_reports`

## 📊 Output Reports

### JSON Report (`metadata_removal_report_YYYYMMDD_HHMMSS.json`)
Complete structured data including:
```json
{
  "removal_summary": {
    "total_files": 10,
    "successfully_cleaned": 8,
    "failed_cleaning": 1,
    "no_metadata_found": 1
  },
  "detailed_results": [
    {
      "filename": "photo.jpg",
      "status": "cleaned",
      "original_metadata": {...},
      "removal_result": {...}
    }
  ]
}
```

### CSV Report (`metadata_removal_report_YYYYMMDD_HHMMSS.csv`)
Tabular format with columns:
- Filename, Status, File Size, Original Metadata Count
- Removal Success, Method Used, Processing Time
- Error Information (if applicable)

### Summary Report (`removal_summary.txt`)
Human-readable overview:
- Processing statistics
- Success/failure rates
- Directory information
- Available libraries status

## 🔍 What Gets Removed

### Image Files (EXIF Data):
- **Camera Information**: Make, model, lens details
- **GPS Coordinates**: Location where photo was taken
- **Timestamps**: When photo was taken/modified
- **Camera Settings**: ISO, aperture, shutter speed, flash
- **Software Information**: Editing software used
- **User Comments**: Any embedded text

### Audio Files (ID3 Tags):
- **Track Information**: Title, artist, album, genre
- **Technical Data**: Bitrate, encoding information
- **Embedded Artwork**: Album covers and images
- **Comments**: User-added descriptions
- **Copyright Information**: Rights and attribution

### PDF Documents:
- **Document Properties**: Title, subject, author
- **Creation Data**: Creation date, modification date
- **Software Information**: Creator application
- **User Information**: Last modified by

## ⚠️ Important Safety Notes

### Privacy Protection:
- **Original files are NEVER modified** - they remain in the input directory
- **Cleaned files are saved separately** in the output directory
- **Always verify cleaned files** before deleting originals
- **Test with sample files first** before processing important documents

### Limitations:
- **Some metadata may be embedded deeply** and require specialized tools
- **Video file support is limited** - files are copied without modification
- **Encrypted or password-protected files** cannot be processed
- **Some proprietary formats** may not be fully supported

## 🧪 Testing

Run the test suite to verify everything works:

```bash
python test_metadata_remover.py
```

The test creates sample files and verifies:
- ✅ All libraries are properly installed
- ✅ Metadata removal functions work correctly
- ✅ Report generation is successful
- ✅ File processing handles errors gracefully

## 🔧 Command Line Options

```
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

## 🛡️ Security Considerations

### Best Practices:
1. **Always backup original files** before processing
2. **Test with non-critical files first**
3. **Verify metadata removal** using external tools if needed
4. **Be aware that some metadata may remain** in file structures
5. **Consider additional tools** for maximum privacy protection

### When to Use:
- ✅ Sharing photos publicly
- ✅ Publishing documents online
- ✅ Protecting location privacy
- ✅ Removing personal information from files
- ✅ Compliance with privacy regulations

## 🔧 Troubleshooting

### Common Issues:

1. **"Permission denied" errors**:
   - Ensure files aren't open in other applications
   - Check file/folder permissions
   - Run as administrator if necessary

2. **"Module not found" errors**:
   - Install missing packages: `pip install Pillow pandas mutagen PyPDF2`
   - Verify Python installation

3. **Files not processed**:
   - Check file formats are supported
   - Verify files aren't corrupted
   - Check log files for specific errors

4. **Incomplete metadata removal**:
   - Some formats store metadata in multiple locations
   - Consider using additional specialized tools
   - Verify removal with metadata analysis tools

### Getting Help:
1. Check the processing log for detailed error information
2. Run the test suite to verify installation
3. Review the summary report for processing statistics

## 📈 Performance Notes

- **Processing speed depends on**:
  - File count and sizes
  - Available system memory
  - Storage device speed (SSD vs HDD)
  
- **Optimization tips**:
  - Process files in smaller batches for very large collections
  - Ensure sufficient disk space for output files
  - Close unnecessary applications during processing

## 🆚 Comparison with ExifTool

| Feature | This Tool | ExifTool |
|---------|-----------|----------|
| **Ease of Use** | GUI + Simple scripts | Command-line only |
| **Batch Processing** | ✅ Built-in | ✅ Requires scripting |
| **Report Generation** | ✅ CSV/JSON reports | ❌ Manual logging |
| **Safety** | ✅ Preserves originals | ⚠️ Can overwrite |
| **Audio Support** | ✅ ID3 tag removal | ✅ Comprehensive |
| **PDF Support** | ✅ Basic metadata | ✅ Comprehensive |
| **Learning Curve** | 🟢 Low | 🟡 Medium |

## 📄 License

This tool is provided as-is for privacy protection and educational purposes. Use responsibly and always verify results for critical applications.

## 🔄 Version History

- **v1.0** - Initial release with basic removal capabilities
- **v1.1** - Added GUI interface and comprehensive reporting
- **v1.2** - Enhanced safety features and PDF support
- **v1.3** - Improved error handling and batch processing
