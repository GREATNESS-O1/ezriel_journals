from PIL import Image

def remove_white_bg(input_path, output_path):
    img = Image.open(input_path).convert("RGBA")
    pixels = img.load()
    w, h = img.size
    
    threshold = 235
    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            if r > threshold and g > threshold and b > threshold:
                dist = 255 - min(r, g, b)
                alpha = int(255 * (dist / (255 - threshold)))
                pixels[x, y] = (r, g, b, alpha)
    
    img.save(output_path, "PNG", optimize=True)
    print(f"Background removed: {output_path}")

if __name__ == "__main__":
    remove_white_bg(
        r"assets\images\product-executive-src.jpg",
        r"assets\images\product-executive.png"
    )
