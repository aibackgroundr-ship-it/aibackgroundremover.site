import sys
import os
from rembg import remove
from PIL import Image

def process_image(input_path, output_path):
    try:
        # Open the input image
        input_image = Image.open(input_path)
        
        # Remove background
        output_image = remove(input_image)
        
        # Save the output image as PNG (transparent)
        output_image.save(output_path, "PNG")
        
        print(f"Successfully processed: {output_path}")
        return True
    except Exception as e:
        print(f"Error processing image: {str(e)}", file=sys.stderr)
        return False

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python process.py <input_path> <output_path>")
        sys.exit(1)
        
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    if not os.path.exists(input_path):
        print(f"Input file does not exist: {input_path}", file=sys.stderr)
        sys.exit(1)
        
    success = process_image(input_path, output_path)
    if not success:
        sys.exit(1)
