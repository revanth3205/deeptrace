from PIL import Image
from PIL.ExifTags import TAGS
import re

def find_links_in_metadata(image_path):
    img = Image.open(image_path)
    exif_data = img.getexif()

    links = []
    for tag, value in exif_data.items():
        decoded = TAGS.get(tag, tag)
        if isinstance(value, bytes):
            try:
                value = value.decode()
            except:
                continue
        match = re.findall(r'https?://\S+', str(value))
        links.extend(match)

    return set(links)

print(find_links_in_metadata("informationofimage/encoded.jpg"))
