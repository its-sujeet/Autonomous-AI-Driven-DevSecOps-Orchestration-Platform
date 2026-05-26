import os
import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def convert_md_to_docx(md_path, docx_path):
    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found")
        return

    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line:
            doc.add_paragraph()
            continue

        # Headers
        if line.startswith('# '):
            h = doc.add_heading(line[2:].strip(), level=0)
            h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif line.startswith('## '):
            h = doc.add_heading(line[3:].strip(), level=1)
            h.alignment = WD_ALIGN_PARAGRAPH.LEFT
        elif line.startswith('### '):
            h = doc.add_heading(line[4:].strip(), level=2)
        elif line.startswith('#### '):
            h = doc.add_heading(line[5:].strip(), level=3)
        
        # Horizontal Rule
        elif line == '---':
            doc.add_page_break()
        
        # Lists
        elif line.startswith('- ') or line.startswith('* '):
            p = doc.add_paragraph(line[2:].strip(), style='List Bullet')
        elif re.match(r'^\d+\.', line):
            p = doc.add_paragraph(line[line.find('.')+1:].strip(), style='List Number')
        
        # Regular text with bold handling
        else:
            p = doc.add_paragraph()
            # Handle **bold**
            parts = re.split(r'(\*\*.*?\*\*)', line)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                else:
                    p.add_run(part)

    doc.save(docx_path)
    print(f"Successfully converted {md_path} to {docx_path}")

if __name__ == "__main__":
    md_file = "/run/media/anon/mint/home/anon_mint/sem6_projects/devops/FINAL_SENTINEL_PROJECT_REPORT.md"
    docx_file = "/run/media/anon/mint/home/anon_mint/sem6_projects/devops/SENTINEL_FINAL_REPORT.docx"
    convert_md_to_docx(md_file, docx_file)
