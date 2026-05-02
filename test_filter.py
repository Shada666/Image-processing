from processing.filters import (
    load_image, resize_image, to_grayscale,
    apply_blur, detect_edges, equalize_histogram,
    save_image, process_single_image
)

TEST_INPUT  = "images-input/test.jpg"
TEST_OUTPUT = "images-output/test_result.jpg"

def test_all():
    print("Testing filters.py ...")

    img = load_image(TEST_INPUT)
    print(f"load_image     : {img.shape}")

    img = resize_image(img)
    print(f"resize_image   : {img.shape}")

    gray = to_grayscale(img)
    print(f"to_grayscale   : {gray.shape}")

    blurred = apply_blur(gray)
    print(f"apply_blur     : OK")

    equalized = equalize_histogram(blurred)
    print(f"equalize_hist  : OK")

    edges = detect_edges(equalized)
    print(f"detect_edges   : {edges.shape}")

    save_image(edges, TEST_OUTPUT)
    print(f"save_image     : saved to {TEST_OUTPUT}")

    print("\nAll functions working!")

if __name__ == "__main__":
    test_all()