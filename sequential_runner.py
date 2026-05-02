import time
import os
from processing.filters import process_single_image

def run_sequential(input_folder, output_folder):
    
    # collect all image files in the input folder
    image_files = [
        os.path.join(input_folder, f)
        for f in os.listdir(input_folder)
        if f.lower().endswith(('.jpg', '.png', '.jpeg'))
    ]

    if not image_files:
        print("No images found in input folder!")
        return 0, 0

    print(f"Found {len(image_files)} images")
    print("Starting sequential processing...")

    start = time.time()

    for i, img_path in enumerate(image_files):
        filename = os.path.basename(img_path)
        output_path = os.path.join(output_folder, filename)
        
        process_single_image(img_path, output_path)
        print(f"[{i+1}/{len(image_files)}] Done: {filename}")

    end = time.time()
    duration = end - start

    print(f"\nSequential finished!")
    print(f"Images    : {len(image_files)}")
    print(f"Time      : {duration:.2f}s")
    print(f"Avg/image : {duration/len(image_files):.2f}s")

    return duration, len(image_files)


if __name__ == "__main__":
    INPUT_FOLDER  = "images-input"
    OUTPUT_FOLDER = "images-output/sequential"

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    run_sequential(INPUT_FOLDER, OUTPUT_FOLDER)