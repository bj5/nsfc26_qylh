import re

with open('/Users/jerryliu/Desktop/nsfc/combined_raw.txt', 'r', encoding='utf-8') as f:
    raw_lines = [line.strip() for line in f if line.strip()]

md_lines = []

i = 0
n = len(raw_lines)

# Main title
md_lines.append('# 企业创新发展联合基金项目指南\n')

def is_domain_header(line):
    return bool(re.match(r'^[一二三四五六七八九十]+、.*领域$', line))

def is_project_type(line):
    return line in ['集成项目', '重点支持项目']

def is_company_name(line):
    return any(c in line for c in ['公司', '集团', '股份']) and len(line) < 30

def is_direction_header(line):
    # e.g., 1. 海上油气藏...（申请代码1...）
    return bool(re.match(r'^\d+\.\s*', line))

def is_sub_item(line):
    # e.g., （1）...
    return bool(re.match(r'^\（\d+\）|\(\d+\)', line))

while i < n:
    line = raw_lines[i]
    
    # Check domain header (e.g. 一、石油化工领域)
    if is_domain_header(line):
        md_lines.append(f'\n## {line}\n')
        i += 1
        continue
        
    # Check project type (集成项目 / 重点支持项目)
    if is_project_type(line):
        md_lines.append(f'\n### {line}\n')
        i += 1
        continue

    # Check direction header (e.g. 1. 海上油气藏...（申请代码...）)
    if is_direction_header(line):
        md_lines.append(f'\n#### {line}\n')
        i += 1
        continue
        
    # Check sub item (e.g. （1）...)
    if is_sub_item(line):
        md_lines.append(f'\n- **{line[:5]}** {line[5:]}')
        i += 1
        continue

    # Paragraph text joining
    # If line is regular text, join with following regular text lines if they belong to same paragraph
    curr_para = [line]
    while i + 1 < n:
        next_line = raw_lines[i + 1]
        if (is_domain_header(next_line) or is_project_type(next_line) or 
            is_direction_header(next_line) or is_sub_item(next_line) or
            next_line.startswith('科学目标：') or next_line.startswith('主要研究内容：') or
            next_line.startswith('技术领域：') or next_line.startswith('研究目的及意义：') or
            next_line.startswith('本集成项目的申请应') or is_company_name(next_line)):
            break
        curr_para.append(next_line)
        i += 1
        
    merged_text = "".join(curr_para)
    md_lines.append(f'{merged_text}\n')
    i += 1

output_md = "/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md"
with open(output_md, 'w', encoding='utf-8') as f:
    f.write("\n".join(md_lines))

print(f"Generated {output_md} successfully.")
