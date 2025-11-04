from PIL import Image, ImageFilter
import os

# Input image (place directly in this folder)
input_image = "city.jpg"

# Output folder and file
output_folder = "output"
output_image = "blurred_city.jpg"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Open the image
try:
    img = Image.open(input_image)
    print("✅ Image loaded successfully.")
except FileNotFoundError:
    print("❌ city.jpg not found! Please add your image to the folder.")
    exit()

# Apply a stronger Gaussian Blur
# Increase radius for more blur — try 8, 10, or even 15 for stronger effects
blur_radius = 10  
blurred = img.filter(ImageFilter.GaussianBlur(radius=blur_radius))

# Save the blurred image
output_path = os.path.join(output_folder, output_image)
blurred.save(output_path)

print(f"✅ Strong Gaussian Blur applied successfully (radius = {blur_radius})!")
print(f"📁 Output saved at: {output_path}")
