from pdf2image import convert_from_path
from PIL import Image

# Disable decompression bomb warning
Image.MAX_IMAGE_PIXELS = None

pdf_path = r'E:\GSOC\Handwriting_pdf\AHPG-GPAH 1&#x3a;1716,A.35 – 1744.pdf'

images = convert_from_path(
    pdf_path,
    dpi=500,   
    poppler_path=r'C:\Program Files\poppler-25.12.0\Library\bin'
)

for i, img in enumerate(images):
    img.save(f'page_{i+1}.jpg', 'JPEG')

print("Done!")