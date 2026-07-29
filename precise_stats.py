import re
from collections import defaultdict

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix space issues in headers if any
text = re.sub(r'集成\s+项目', '集成项目', text)
text = re.sub(r'重点\s+支持\s+项目', '重点支持项目', text)

lines = text.split('\n')

current_domain = "未指定领域"
current_type = "未指定类型"
current_company = "未指定企业"

stats = []

for idx, line in enumerate(lines):
    l = line.strip()
    if not l:
        continue
        
    # Check domain header (## 一、石油化工领域)
    if re.match(r'^##\s+[一二三四五六七八九十]+、.*领域', l):
        current_domain = re.sub(r'^##\s+', '', l)
        current_company = "未指定企业"
        continue
        
    # Check type header
    if '集成项目' in l and len(l) <= 15:
        current_type = '集成项目'
        continue
    elif '重点支持项目' in l and len(l) <= 15:
        current_type = '重点支持项目'
        continue
        
    # Check company header (**资助企业/合作方**：xxx)
    if l.startswith('**资助企业/合作方**：'):
        comp = l.replace('**资助企业/合作方**：', '').strip()
        # Avoid contact info section
        if not ('科技部' in comp or '联系人' in comp or '信息化部' in comp or '管理部' in comp or '科创部' in comp or '电话' in comp):
            current_company = comp
        else:
            current_company = "联系方式区域"
        continue
        
    # Check direction heading (#### 1. xxx)
    if l.startswith('#### '):
        direction_title = l.replace('#### ', '').strip()
        if current_company != "联系方式区域":
            stats.append({
                'domain': current_domain,
                'company': current_company,
                'type': current_type,
                'title': direction_title
            })

grouped = defaultdict(lambda: defaultdict(lambda: {
    '集成项目': 0, '重点支持项目': 0,
    '集成项目列表': [], '重点支持项目列表': []
}))

for item in stats:
    d = item['domain']
    c = item['company']
    t = item['type']
    grouped[d][c][t] += 1
    grouped[d][c][t + '列表'].append(item['title'])

print("# 2026年度国家自然科学基金企业创新发展联合基金\n## 各领域出资企业及项目类型统计明细表\n")

print("| 领域 | 出资/合作企业 | 集成项目 | 重点支持项目 | 合计方向数 |")
print("| :--- | :--- | :---: | :---: | :---: |")

total_integ_all = 0
total_key_all = 0

for d, companies in grouped.items():
    for c, counts in companies.items():
        integ = counts['集成项目']
        key_supp = counts['重点支持项目']
        tot = integ + key_supp
        total_integ_all += integ
        total_key_all += key_supp
        print(f"| {d} | {c} | {integ} | {key_supp} | **{tot}** |")

print(f"\n**全指南汇总**：集成项目 **{total_integ_all}** 项，重点支持项目 **{total_key_all}** 项，共计 **{total_integ_all + total_key_all}** 个研究方向。\n")

