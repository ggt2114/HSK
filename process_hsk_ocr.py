import pdfplumber
import pytesseract
from PIL import Image
import os
import json
import time

import sys

# Configuration
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
tessdata_dir = r"d:\HSK\tessdata"
os.environ['TESSDATA_PREFIX'] = tessdata_dir

# Default paths
default_pdf = r'd:\HSK\HSK1 XANH LÁ 1.pdf'
default_json = r'd:\HSK\hsk1_full_content.json'

# Use CLI args if provided: python process_hsk_ocr.py "new_file.pdf" "output.json"
pdf_path = sys.argv[1] if len(sys.argv) > 1 else default_pdf
output_json = sys.argv[2] if len(sys.argv) > 2 else default_json
log_file = r'd:\HSK\ocr_progress.log'

def log(msg):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}"
    print(line)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def process_pdf():
    results = []
    
    try:
        log("Starting OCR processing...")
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            log(f"Total pages: {total_pages}")
            
            for i, page in enumerate(pdf.pages):
                page_num = i + 1
                log(f"Processing page {page_num}/{total_pages}...")
                
                try:
                    # Convert to image
                    im = page.to_image(resolution=300)
                    
                    # Perform OCR
                    text = pytesseract.image_to_string(
                        im.original, 
                        lang='chi_sim+vie+eng', 
                        config='--psm 3' # Automatic page segmentation with no OSD
                    )
                    
                    results.append({
                        "page": page_num,
                        "text": text
                    })
                    
                    # Save intermediate result every 10 pages
                    if page_num % 10 == 0:
                        with open(output_json, 'w', encoding='utf-8') as f:
                            json.dump(results, f, ensure_ascii=False, indent=2)
                        log(f"Saved progress at page {page_num}")
                        
                except Exception as e:
                    log(f"Error on page {page_num}: {e}")
                    results.append({
                        "page": page_num,
                        "error": str(e)
                    })
        
        # Final save
        with open(output_json, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        log("Completed successfully.")
        
    except Exception as e:
        log(f"Fatal error: {e}")

if __name__ == "__main__":
    # Clear log
    with open(log_file, "w") as f:
        f.write("")
    process_pdf()
