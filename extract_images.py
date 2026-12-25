import fitz
import os

pdf_path = r"C:\Users\ADMIN\.gemini\antigravity-ide\brain\6cd8a3c1-937a-4477-b858-a0b088f4c70b\.user_uploaded\media_1791125079638.pdf"
output_dir = r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang\images"
os.makedirs(output_dir, exist_ok=True)

doc = fitz.open(pdf_path)
print(f"Total pages: {len(doc)}")

img_count = 0
for page_num in range(len(doc)):
    page = doc[page_num]
    image_list = page.get_images(full=True)
    if image_list:
        print(f"Page {page_num + 1} has {len(image_list)} images:")
        for img_idx, img_info in enumerate(image_list):
            xref = img_info[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            img_filename = f"page_{page_num+1}_img_{img_idx+1}_{xref}.{image_ext}"
            img_filepath = os.path.join(output_dir, img_filename)
            with open(img_filepath, "wb") as f:
                f.write(image_bytes)
            print(f"  -> Saved {img_filename}, format {image_ext}, size {len(image_bytes)} bytes")
            img_count += 1

print(f"\nTotal extracted images: {img_count}")
