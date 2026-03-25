import os
import sys
from PIL import Image

SUPPORTED_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp")

def images_to_pdf(input_folder, output_pdf):
    # Collect supported image files
    files = [
        f for f in os.listdir(input_folder)
        if f.lower().endswith(SUPPORTED_EXTENSIONS)
    ]

    files.sort()

    if not files:
        print("No supported image files found.")
        return

    image_list = []

    for file in files:
        path = os.path.join(input_folder, file)
        img = Image.open(path)

        # Convert all images to RGB (required for PDF)
        if img.mode != "RGB":
            img = img.convert("RGB")

        image_list.append(img)

    # Save as PDF
    image_list[0].save(
        output_pdf,
        save_all=True,
        append_images=image_list[1:]
    )

    print(f"PDF created: {output_pdf}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python images_to_pdf.py <input_folder> <output_pdf>")
    else:
        images_to_pdf(sys.argv[1], sys.argv[2])