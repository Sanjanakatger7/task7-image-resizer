import os
from PIL import Image

# Input and output folders
INPUT_FOLDER = "input_images"
OUTPUT_FOLDER = "output_images"

# Desired size
NEW_SIZE = (800, 800)  # width, height

def resize_images():
    # Create output folder if not exists
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    for filename in os.listdir(INPUT_FOLDER):
        file_path = os.path.join(INPUT_FOLDER, filename)

        # Skip non-files
        if not os.path.isfile(file_path):
            continue

        try:
            with Image.open(file_path) as img:
                # Resize and convert to RGB (to handle PNG/JPG issues)
                img_resized = img.resize(NEW_SIZE)
                img_resized = img_resized.convert("RGB")

                # Save as JPG in output folder
                name, _ = os.path.splitext(filename)
                out_path = os.path.join(OUTPUT_FOLDER, f"{name}.jpg")
                img_resized.save(out_path, "JPEG")
                print(f"✔ Resized and saved: {out_path}")

        except Exception as e:
            print(f"❌ Failed on {filename}: {e}")

if __name__ == "__main__":
    resize_images()
