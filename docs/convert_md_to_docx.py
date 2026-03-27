from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

# Read the markdown file
with open('OpenClaw大龙虾安装助手产品方案.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Create document
doc = Document()

# Title
title = doc.add_heading('OpenClaw大龙虾一站式安装服务包', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Subtitle
subtitle = doc.add_paragraph('产品方案文档')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# Add version info
doc.add_paragraph('版本: v1.0  |  日期: 2026-03-13  |  作者: 大力哥（技术实施官）').alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# Parse and add content
lines = content.split('\n')
current_table = []

def parse_line(line):
    if line.startswith('# '):
        return ('h1', line[2:])
    elif line.startswith('## '):
        return ('h2', line[3:])
    elif line.startswith('### '):
        return ('h3', line[4:])
    elif line.startswith('#### '):
        return ('h4', line[5:])
    elif line.strip().startswith('- ') or line.strip().startswith('* '):
        return ('li', line.strip()[2:])
    elif line.strip().startswith('|') and '|' in line[1:]:
        return ('table', line)
    elif line.strip().startswith('**') and line.strip().endswith('**'):
        return ('bold', line.strip().replace('**', ''))
    else:
        return ('p', line)

for line in lines[7:]:
    if not line.strip():
        continue
    
    if '|' in line and line.strip().startswith('|'):
        if set(line.strip().replace('|', '').replace('-', '').replace(':', '')) == set():
            continue
        current_table.append(line)
    else:
        if current_table:
            headers = [h.strip() for h in current_table[0].split('|')[1:-1]]
            table = doc.add_table(rows=len(current_table)-1, cols=len(headers))
            table.style = 'Table Grid'
            
            for i, row in enumerate(current_table[1:]):
                cells = [c.strip() for c in row.split('|')[1:-1]]
                for j, cell in enumerate(cells):
                    if j < len(headers):
                        table.rows[i].cells[j].text = cell
            current_table = []
        
        result = parse_line(line)
        if result[0] == 'h1':
            doc.add_heading(result[1], 0)
        elif result[0] == 'h2':
            doc.add_heading(result[1], 1)
        elif result[0] == 'h3':
            doc.add_heading(result[1], 2)
        elif result[0] == 'li':
            doc.add_paragraph(result[1], style='List Bullet')
        elif result[0] == 'p' and result[1]:
            p = doc.add_paragraph()
            text = result[1]
            if '**' in text:
                parts = text.split('**')
                for k, part in enumerate(parts):
                    if k % 2 == 1:
                        p.add_run(part).bold = True
                    elif part:
                        p.add_run(part)
            else:
                p.add_run(text)

# Save
doc.save('OpenClaw大龙虾安装助手产品方案.docx')
print('Word文档已生成: OpenClaw大龙虾安装助手产品方案.docx')
