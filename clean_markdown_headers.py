import re

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix space issues in headers
text = re.sub(r'(?m)^集成\s*项\s*目\s*$', '### 集成项目', text)
text = re.sub(r'(?m)^重点\s*支\s*持\s*项\s*目\s*$', '### 重点支持项目', text)
text = re.sub(r'(?m)^###\s*集成\s*项\s*目\s*$', '### 集成项目', text)
text = re.sub(r'(?m)^###\s*重点\s*支\s*持\s*项\s*目\s*$', '### 重点支持项目', text)

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'w', encoding='utf-8') as f:
    f.write(text)

with open('/Users/jerryliu/Desktop/nsfc/2026年度企业创新发展联合基金项目指南.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed headers in markdown files.")
