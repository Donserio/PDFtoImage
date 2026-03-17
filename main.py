import os
from pdf2image import convert_from_path
from pathlib import Path

def pdf_to_images(pdf_path, output_folder="output"):
    """
    Convert PDF pages to images.
    
    Args:
        pdf_path (str): Path to the PDF file
        output_folder (str): Folder to save images
    """
    try:
        # Create output folder if it doesn't exist
        Path(output_folder).mkdir(exist_ok=True)
        
        # Convert PDF to images
        images = convert_from_path(pdf_path)
        
        # Save each page as an image
        for i, image in enumerate(images, 1):
            image_path = os.path.join(output_folder, f"page_{i}.png")
            image.save(image_path, "PNG")
            print(f"Saved: {image_path}")
        
        print(f"✓ Conversion complete! {len(images)} page(s) converted.")
        
    except FileNotFoundError:
        print(f"Error: PDF file '{pdf_path}' not found.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Example usage
    pdf_file = "sample.pdf"  # Replace with your PDF file
    pdf_to_images(pdf_file)