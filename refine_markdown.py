import re

with open('/Users/jerryliu/Desktop/nsfc/combined_raw.txt', 'r', encoding='utf-8') as f:
    lines = [l.strip() for l in f if l.strip()]

# Step 1: Pre-process lines to join broken title lines and broken parentheses
processed_lines = []
i = 0
n = len(lines)

while i < n:
    line = lines[i]
    
    # If line is a direction header start (e.g. 1. xxx 或者 12. xxx)
    if re.match(r'^\d+\.\s*', line):
        title_parts = [line]
        # Keep consuming next lines if they belong to the title (e.g. （申请代码...）)
        while i + 1 < n:
            next_line = lines[i + 1]
            if ('申请代码' in next_line or next_line.endswith('代码）') or next_line.endswith('代码)') or 
                next_line.startswith('代码）') or next_line.startswith('代码)') or 
                next_line.startswith('选择') or next_line.startswith('的下属')):
                title_parts.append(next_line)
                i += 1
            else:
                break
        processed_lines.append("".join(title_parts))
        i += 1
        continue
    else:
        processed_lines.append(line)
        i += 1

# Step 2: Build Markdown
md_out = []
md_out.append('# 2026年度国家自然科学基金企业创新发展联合基金项目指南\n')

i = 0
n = len(processed_lines)

while i < n:
    line = processed_lines[i]
    
    # 1. 领域大标题 (e.g. 一、石油化工领域)
    if re.match(r'^[一二三四五六七八九十]+、.*领域$', line):
        md_out.append(f'\n## {line}\n')
        i += 1
        continue
        
    # 2. 项目类别 (集成项目 / 重点支持项目)
    if line in ['集成项目', '重点支持项目']:
        md_out.append(f'\n### {line}\n')
        i += 1
        continue
        
    # 3. 企业名称 (如 中国海洋石油集团有限公司, 国家电网有限公司)
    if (any(c in line for c in ['集团', '公司', '股份']) and len(line) <= 30 and 
        not line.startswith('针对') and not line.startswith('研究') and not line.startswith('本集成')):
        md_out.append(f'\n**资助企业/合作方**：{line}\n')
        i += 1
        continue
        
    # 4. 方向标题 (e.g. 1. 海上油气藏...)
    if re.match(r'^\d+\.\s*', line):
        md_out.append(f'\n#### {line}\n')
        i += 1
        continue
        
    # 5. 子序号条目 (e.g. （1）xxx)
    if re.match(r'^\（\d+\）|\(\d+\)', line):
        # Extract the bullet title and paragraph
        bullet_match = re.match(r'^（(\d+)）(.*)', line)
        if bullet_match:
            num = bullet_match.group(1)
            rest = bullet_match.group(2)
            md_out.append(f'\n- **（{num}）** {rest}')
        else:
            md_out.append(f'\n- {line}')
        i += 1
        continue

    # 6. 特殊段落前缀标红/加粗 (科学目标：, 主要研究内容：, 技术领域：, 研究目的及意义：, 本集成项目的申请应...)
    prefixes = ['科学目标：', '主要研究内容：', '技术领域：', '研究目的及意义：', '本集成项目的申请应', '说明：', '资助期限：', '资助强度：']
    matched_prefix = None
    for p in prefixes:
        if line.startswith(p):
            matched_prefix = p
            break
            
    if matched_prefix:
        curr_para = [line]
        while i + 1 < n:
            next_l = processed_lines[i + 1]
            if (re.match(r'^[一二三四五六七八九十]+、.*领域$', next_l) or 
                next_l in ['集成项目', '重点支持项目'] or
                re.match(r'^\d+\.\s*', next_l) or
                re.match(r'^\（\d+\）|\(\d+\)', next_l) or
                any(next_l.startswith(p) for p in prefixes) or
                (any(c in next_l for c in ['集团', '公司', '股份']) and len(next_l) <= 30 and not next_l.startswith('针对'))):
                break
            curr_para.append(next_l)
            i += 1
        para_text = "".join(curr_para)
        md_out.append(f'\n> **{para_text[:len(matched_prefix)]}**{para_text[len(matched_prefix):]}\n')
        i += 1
        continue

    # 7. 普通段落拼接
    curr_para = [line]
    while i + 1 < n:
        next_l = processed_lines[i + 1]
        if (re.match(r'^[一二三四五六七八九十]+、.*领域$', next_l) or 
            next_l in ['集成项目', '重点支持项目'] or
            re.match(r'^\d+\.\s*', next_l) or
            re.match(r'^\（\d+\）|\(\d+\)', next_l) or
            any(next_l.startswith(p) for p in prefixes) or
            (any(c in next_l for c in ['集团', '公司', '股份']) and len(next_l) <= 30 and not next_l.startswith('针对'))):
            break
        curr_para.append(next_l)
        i += 1
        
    para_text = "".join(curr_para)
    md_out.append(f'{para_text}\n')
    i += 1

output_file = '/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write("\n".join(md_out))

print(f"Refined markdown saved to {output_file}")
