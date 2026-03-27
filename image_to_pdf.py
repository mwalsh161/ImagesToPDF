from PIL import Image
import sys


def images_to_pdf(image_paths, output_pdf):
    images = []

    for path in image_paths:
        img = Image.open(path)

        # Convert to RGB (required for PDF; handles PNG with alpha)
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        images.append(img)

    if not images:
        raise ValueError("No valid images provided")

    # Save first image and append the rest
    images[0].save(output_pdf, save_all=True, append_images=images[1:])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python script.py output.pdf image1.jpg image2.png ...")
        sys.exit(1)

    output_pdf = sys.argv[1]
    image_paths = sys.argv[2:]

    images_to_pdf(image_paths, output_pdf)
