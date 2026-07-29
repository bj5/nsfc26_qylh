import re

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.split('\n')

current_domain = "未指定领域"
current_type = "未指定类型"
current_company = "未指定企业"

stats = {}

for line in lines:
    l = line.strip()
    if not l:
        continue
        
    # Check domain
    if re.match(r'^##\s+[一二三四五六七八九十]+、.*领域', l):
        current_domain = re.sub(r'^##\s+', '', l)
        current_company = "未指定企业"
        continue
        
    # Check type
    if l in ['### 集成项目', '### 重点支持项目']:
        current_type = l.replace('### ', '')
        continue
        
    # Check company
    if l.startswith('**资助企业/合作方**：'):
        current_company = l.replace('**资助企业/合作方**：', '').strip()
        # Clean contact info if matched contact section
        if '科技部' in current_company or '联系人' in current_company or '信息化部' in current_company:
            current_company = "联系方式区域"
        continue
        
    # Check direction heading (#### 1. xxx)
    if l.startswith('#### '):
        direction_title = l.replace('#### ', '').strip()
        if current_company == "联系方式区域":
            continue
            
        key = (current_domain, current_company, current_type)
        if key not in stats:
            stats[key] = []
        stats[key].append(direction_title)

# Output summary table and breakdown
print(f"Total grouped categories: {len(stats)}")

# Print markdown formatted summary
print("# 企业创新发展联合基金各领域出资企业及项目类型统计表\n")
print("| 领域 | 出资/合作企业 | 集成项目数量 | 重点支持项目数量 | 合计方向数 |")
print("| :--- | :--- | :---: | :---: | :---: |")

# Aggregating by (domain, company)
summary = {}
for (domain, company, ptype), projects in stats.items():
    if company == "未指定企业":
        continue
    dom_comp = (domain, company)
    if dom_comp not in summary:
        summary[dom_comp] = {'集成项目': 0, '重点支持项目': 0, '集成项目列表': [], '重点支持项目列表': []}
    summary[dom_comp][ptype] += len(projects)
    summary[dom_comp][ptype + '列表'].extend(projects)

for (domain, company), counts in summary.items():
    integ = counts['集成项目']
    key_supp = counts['重点支持项目']
    total = integ + key_supp
    print(f"| {domain} | {company} | {integ} | {key_supp} | **{total}** |")

