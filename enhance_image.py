from PIL import Image, ImageEnhance

def enhance_image(input_path, output_path):
    img = Image.open(input_path).convert("RGB")
    
    # Increase contrast
    enhancer_contrast = ImageEnhance.Contrast(img)
    img_contrast = enhancer_contrast.enhance(1.15) # 15% increase
    
    # Increase sharpness (clarity)
    enhancer_sharpness = ImageEnhance.Sharpness(img_contrast)
    img_sharp = enhancer_sharpness.enhance(1.3) # 30% increase
    
    img_sharp.save(output_path, "JPEG", quality=95)
    print(f"Enhanced image saved to {output_path}")

if __name__ == "__main__":
    enhance_image(
        r"assets\images\product-faux-leather.jpg",
        r"assets\images\product-faux-leather.jpg"
    )
