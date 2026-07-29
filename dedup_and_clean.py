import re

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Splitting by double newlines to process block by block
blocks = text.split('\n\n')

clean_blocks = []

for block in blocks:
    b = block.strip()
    if not b:
        continue
        
    # Deduplicate consecutive identical lines within a block
    lines = b.split('\n')
    dedup_lines = []
    for l in lines:
        if dedup_lines and l == dedup_lines[-1]:
            continue
        dedup_lines.append(l)
    
    clean_block = '\n'.join(dedup_lines)
    
    # Deduplicate identical consecutive blocks
    if clean_blocks and clean_block == clean_blocks[-1]:
        continue
        
    # Also check if clean_block is almost identical to previous block
    if clean_blocks and len(clean_block) > 30:
        prev = clean_blocks[-1]
        if clean_block in prev or prev in clean_block:
            # Keep the longer one
            if len(clean_block) > len(prev):
                clean_blocks[-1] = clean_block
            continue
            
    clean_blocks.append(clean_block)

final_text = '\n\n'.join(clean_blocks)

# Fix bullet formatting: '- **（1）** text' -> '- **（1）** text'
final_text = re.sub(r'-\s*\*\*（(\d+)）\*\*\s*', r'- **（\1）** ', final_text)

with open('/Users/jerryliu/Desktop/nsfc/企业创新发展联合基金项目指南.md', 'w', encoding='utf-8') as f:
    f.write(final_text)

print("Deduplicated and cleaned markdown successfully.")
