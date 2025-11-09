from PIL import Image, ExifTags
import re

# -------------------------
# 1. Check EXIF Metadata
# -------------------------
def find_links_in_metadata(image_path):
    img = Image.open(image_path)
    exif_data = img.getexif()

    links = []
    for tag, value in exif_data.items():
        decoded = ExifTags.TAGS.get(tag, tag)
        if isinstance(value, bytes):
            try:
                value = value.decode(errors="ignore")
            except:
                continue
        match = re.findall(r'https?://\S+', str(value))
        links.extend(match)

    return set(links)


# -------------------------
# 2. Check Pixel LSB Data
# -------------------------
def find_links_in_pixels(image_path):
    img = Image.open(image_path)
    width, height = img.size
    binary_data = ""

    # Extract LSBs
    for y in range(height):
        for x in range(width):
            r, g, b = img.getpixel((x, y))[:3]
            binary_data += bin(r)[-1] + bin(g)[-1] + bin(b)[-1]

    # Convert to text
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    message = "".join([chr(int(byte, 2)) for byte in all_bytes if len(byte) == 8])

    # Look for links
    matches = re.findall(r'https?://\S+', message)
    return set(matches)


# -------------------------
# 3. Main Function
# -------------------------
def find_hidden_links(image_path):
    results = {}

    # Metadata scan
    meta_links = find_links_in_metadata(image_path)
    if meta_links:
        results["Metadata"] = meta_links

    # Pixel scan
    pixel_links = find_links_in_pixels(image_path)
    if pixel_links:
        results["Pixels"] = pixel_links

    return results if results else {"Message": "No hidden links found"}


# -------------------------
# Example Usage
# -------------------------
if __name__ == "__main__":
    image_file = "informationofimage/encoded.jpg"
    found_links = find_hidden_links(image_file)

    print("\n🔍 Scan Results for:", image_file)
    for method, links in found_links.items():
        print(f"\n[{method}]")
        if isinstance(links, set):
            for link in links:
                print("👉", link)
        else:
            print(links)
