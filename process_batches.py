import re
from collections import defaultdict

# 1. Format Batch 2 Markdown
with open('/Users/jerryliu/Desktop/nsfc/batch2_raw.txt', 'r', encoding='utf-8') as f:
    b2_lines = [l.strip() for l in f if l.strip()]

md2 = []
md2.append("# 2026年度国家自然科学基金企业创新发展联合基金项目指南（第二批）\n")
md2.append("**发布日期**：2026年2月13日  \n**发布单位**：国家自然科学基金委员会  \n**官方链接**：[https://www.nsfc.gov.cn/p1/3381/2824/101375.html](https://www.nsfc.gov.cn/p1/3381/2824/101375.html)\n")
md2.append("---\n")

i = 0
n = len(b2_lines)

known_companies = [
    '中国石油天然气集团有限公司',
    '中国交通建设集团有限公司',
    '中国华能集团有限公司'
]

known_domains = [
    '石油化工领域',
    '土建与交通领域',
    '新型电力系统领域'
]

while i < n:
    l = b2_lines[i]
    if l in known_domains:
        md2.append(f"\n## {l}\n")
        i += 1
        continue
    if l in ['集成项目', '重点支持项目']:
        md2.append(f"\n### {l}\n")
        i += 1
        continue
    if l in known_companies:
        md2.append(f"\n**资助企业/合作方**：{l}\n")
        i += 1
        continue
    if re.match(r'^\d+\.\s*', l):
        md2.append(f"\n#### {l}\n")
        i += 1
        continue
    if re.match(r'^\（\d+\）|\(\d+\)', l):
        num_m = re.match(r'^\（(\d+)）(.*)', l)
        if num_m:
            md2.append(f"\n- **（{num_m.group(1)}）** {num_m.group(2)}")
        else:
            md2.append(f"\n- {l}")
        i += 1
        continue
    if l.startswith('本集成项目的申请') or l.startswith('一、领域和主要研究方向') or l.startswith('二、申请要求') or l.startswith('三、申请注意事项') or l.startswith('联系方式'):
        md2.append(f"\n> **{l}**\n" if l.startswith('本集成') else f"\n### {l}\n")
        i += 1
        continue
    
    md2.append(f"{l}\n")
    i += 1

with open('/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金项目指南（第二批）.md', 'w', encoding='utf-8') as f:
    f.write("\n".join(md2))

# 2. Format Batch 3 Markdown
with open('/Users/jerryliu/Desktop/nsfc/batch3_raw.txt', 'r', encoding='utf-8') as f:
    b3_lines = [l.strip() for l in f if l.strip()]

md3 = []
md3.append("# 2026年度国家自然科学基金企业创新发展联合基金项目指南（第三批）\n")
md3.append("**发布日期**：2026年5月27日  \n**发布单位**：国家自然科学基金委员会  \n**官方链接**：[https://www.nsfc.gov.cn/p1/3381/2824/136272.html](https://www.nsfc.gov.cn/p1/3381/2824/136272.html)\n")
md3.append("---\n")

i = 0
n = len(b3_lines)

known_companies_3 = ['中粮集团有限公司']
known_domains_3 = ['农粮食品领域']

while i < n:
    l = b3_lines[i]
    if l in known_domains_3:
        md3.append(f"\n## {l}\n")
        i += 1
        continue
    if l in ['集成项目', '重点支持项目']:
        md3.append(f"\n### {l}\n")
        i += 1
        continue
    if l in known_companies_3:
        md3.append(f"\n**资助企业/合作方**：{l}\n")
        i += 1
        continue
    if re.match(r'^\d+\.\s*', l):
        md3.append(f"\n#### {l}\n")
        i += 1
        continue
    if l.startswith('一、领域和主要研究方向') or l.startswith('二、申请要求') or l.startswith('三、申请注意事项') or l.startswith('联系方式'):
        md3.append(f"\n### {l}\n")
        i += 1
        continue
    
    md3.append(f"{l}\n")
    i += 1

with open('/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金项目指南（第三批）.md', 'w', encoding='utf-8') as f:
    f.write("\n".join(md3))

# Rename original batch 1 guide file to (第一批)
with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'r', encoding='utf-8') as f:
    b1_text = f.read()

# Make sure title reflects 第一批
if not b1_text.startswith('# 2026年度国家自然科学基金企业创新发展联合基金项目指南（第一批）'):
    b1_text = b1_text.replace('# 2026年度国家自然科学基金企业创新发展联合基金项目指南', '# 2026年度国家自然科学基金企业创新发展联合基金项目指南（第一批）', 1)

with open('/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金项目指南（第一批）.md', 'w', encoding='utf-8') as f:
    f.write(b1_text)

with open('/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金项目指南.md', 'w', encoding='utf-8') as f:
    f.write(b1_text)

# Build Combined Full Guide
full_combined_md = []
full_combined_md.append("# 2026年度国家自然科学基金企业创新发展联合基金项目指南（第一至三批汇总全集）\n")
full_combined_md.append("> 本文档收录了国家自然科学基金委员会2026年度发布的全部三批企业创新发展联合基金项目指南。\n")
full_combined_md.append("\n---\n\n")
full_combined_md.append(b1_text)
full_combined_md.append("\n\n---\n\n")
full_combined_md.append("\n".join(md2))
full_combined_md.append("\n\n---\n\n")
full_combined_md.append("\n".join(md3))

with open('/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金项目指南（第一至三批汇总全集）.md', 'w', encoding='utf-8') as f:
    f.write("\n".join(full_combined_md))

print("Batch Markdown processing complete!")

