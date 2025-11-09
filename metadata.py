from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def extract_exif(path):
    img = Image.open(path)
    exif_data = img._getexif()
    metadata = {}

    if exif_data:
        for tag, value in exif_data.items():
            decoded = TAGS.get(tag, tag)
            metadata[decoded] = value
    else:
        print("❌ No EXIF data found in this image.")
    return metadata

if __name__ == "__main__":
    image_path = "informationofimage/sample.jpg"  
    data = extract_exif(image_path)
    for k, v in data.items():
        print(f"{k}: {v}")
