from bs4 import BeautifulSoup
import re
import os

# Batch 2 parsing
batch2_path = '/Users/jerryliu/.gemini/antigravity-ide/brain/2596c47a-90ff-4761-b9cd-a507a93c17b7/.system_generated/steps/262/content.md'
with open(batch2_path, 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

detail_p = soup.find('div', class_='detail-p')
paragraphs = [p.get_text().strip() for p in detail_p.find_all('p') if p.get_text().strip()]

with open('/Users/jerryliu/Desktop/nsfc/batch2_raw.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(paragraphs))

# Batch 3 parsing
batch3_path = '/Users/jerryliu/.gemini/antigravity-ide/brain/2596c47a-90ff-4761-b9cd-a507a93c17b7/.system_generated/steps/277/content.md'
with open(batch3_path, 'r', encoding='utf-8') as f:
    soup3 = BeautifulSoup(f.read(), 'html.parser')

detail_p3 = soup3.find('div', class_='detail-p')
paragraphs3 = [p.get_text().strip() for p in detail_p3.find_all('p') if p.get_text().strip()]

with open('/Users/jerryliu/Desktop/nsfc/batch3_raw.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(paragraphs3))

print("Extracted raw text for Batch 2 and Batch 3.")
