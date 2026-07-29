import re
from collections import defaultdict

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.split('\n')

current_domain = "未指定领域"
current_type = "未指定类型"
current_company = "未指定企业"

stats = []

for line in lines:
    l = line.strip()
    if not l:
        continue
        
    if re.match(r'^##\s+[一二三四五六七八九十]+、.*领域', l):
        current_domain = re.sub(r'^##\s+', '', l)
        current_company = "未指定企业"
        continue
        
    if '集成项目' in l and len(l) <= 15:
        current_type = '集成项目'
        continue
    elif '重点支持项目' in l and len(l) <= 15:
        current_type = '重点支持项目'
        continue
        
    if l.startswith('**资助企业/合作方**：'):
        comp = l.replace('**资助企业/合作方**：', '').strip()
        if not ('科技部' in comp or '联系人' in comp or '信息化部' in comp or '管理部' in comp or '科创部' in comp or '电话' in comp):
            current_company = comp
        else:
            current_company = "联系方式区域"
        continue
        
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

md = []
md.append("# 2026年度国家自然科学基金企业创新发展联合基金\n# 各领域出资企业与项目类型统计明细表\n")

md.append("## 一、 整体统计总揽表\n")
md.append("| 领域名称 | 出资 / 合作企业 | 集成项目数量 | 重点支持项目数量 | 合计方向数 |")
md.append("| :--- | :--- | :---: | :---: | :---: |")

total_integ_all = 0
total_key_all = 0

for d, companies in grouped.items():
    for c, counts in companies.items():
        integ = counts['集成项目']
        key_supp = counts['重点支持项目']
        tot = integ + key_supp
        total_integ_all += integ
        total_key_all += key_supp
        md.append(f"| {d} | {c} | {integ} | {key_supp} | **{tot}** |")

md.append(f"| **全指南合计** | **共 17 家企业** | **{total_integ_all}** | **{total_key_all}** | **{total_integ_all + total_key_all}** |\n")

md.append("--- \n")
md.append("## 二、 各领域及企业项目方向详细清单\n")

for d, companies in grouped.items():
    md.append(f"### {d}\n")
    for c, counts in companies.items():
        integ_list = counts['集成项目列表']
        key_list = counts['重点支持项目列表']
        md.append(f"#### 【资助企业】：{c}（集成 {len(integ_list)} 项，重点支持 {len(key_list)} 项，共 {len(integ_list) + len(key_list)} 项）\n")
        
        if integ_list:
            md.append("##### 1. 集成项目：")
            for t in integ_list:
                md.append(f"- {t}")
            md.append("")
            
        if key_list:
            md.append("##### 2. 重点支持项目：")
            for t in key_list:
                md.append(f"- {t}")
            md.append("")

out_file = '/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金各领域出资企业与项目类型统计表.md'
with open(out_file, 'w', encoding='utf-8') as f:
    f.write("\n".join(md))

print(f"Stats markdown file created successfully: {out_file}")

