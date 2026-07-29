import os
import subprocess
from PIL import Image

out_dir = '/Users/jerryliu/Desktop/nsfc/page_ocr_texts'
temp_dir = '/Users/jerryliu/Desktop/nsfc/temp_chunks'
os.makedirs(out_dir, exist_ok=True)
os.makedirs(temp_dir, exist_ok=True)

ocr_bin = '/Users/jerryliu/Desktop/nsfc/ocr_bin'

for page_idx in range(1, 10):
    img_path = f'/Users/jerryliu/Desktop/nsfc/page_images/page_{page_idx}.jpg'
    if not os.path.exists(img_path):
        print(f"Skipping {img_path}, not found.")
        continue
    
    img = Image.open(img_path)
    width, height = img.size
    chunk_h = 3000
    overlap = 150
    
    page_lines = []
    
    y = 0
    chunk_idx = 0
    while y < height:
        y_end = min(y + chunk_h, height)
        box = (0, y, width, y_end)
        crop_img = img.crop(box)
        chunk_file = os.path.join(temp_dir, f'page_{page_idx}_chunk_{chunk_idx}.jpg')
        crop_img.save(chunk_file, quality=95)
        
        res = subprocess.run([ocr_bin, chunk_file], capture_output=True, text=True)
        chunk_lines = [line.strip() for line in res.stdout.split('\n') if line.strip()]
        
        for line in chunk_lines:
            # Deduplicate if line matches recent lines
            if page_lines and line == page_lines[-1]:
                continue
            if len(page_lines) >= 2 and line == page_lines[-2]:
                continue
            page_lines.append(line)
            
        chunk_idx += 1
        if y_end == height:
            break
        y += chunk_h - overlap
        
    out_file = os.path.join(out_dir, f'page_{page_idx}.txt')
    with open(out_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(page_lines))
        
    print(f"Page {page_idx} processed: {len(page_lines)} lines, {sum(len(l) for l in page_lines)} chars.")

