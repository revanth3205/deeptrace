from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
from geopy.geocoders import Nominatim


def get_exif_data(image):
    """Extract EXIF data from an image file."""
    exif_data = {}
    info = image._getexif()
    if info:
        for tag, value in info.items():
            decoded = TAGS.get(tag, tag)
            if decoded == "GPSInfo":
                gps_data = {}
                for t in value:
                    sub_decoded = GPSTAGS.get(t, t)
                    gps_data[sub_decoded] = value[t]
                exif_data["GPSInfo"] = gps_data
            else:
                exif_data[decoded] = value
    return exif_data


def convert_to_degrees(value):
    """Convert GPS coordinates (DMS) to float degrees."""
    d = float(value[0])
    m = float(value[1])
    s = float(value[2])
    return d + (m / 60.0) + (s / 3600.0)


def get_gps_coordinates(image_path):
    """Return latitude and longitude from an image, if available."""
    img = Image.open(image_path)
    exif_data = get_exif_data(img)

    if "GPSInfo" not in exif_data:
        return None  # No GPS info

    gps_info = exif_data["GPSInfo"]

    try:
        lat = convert_to_degrees(gps_info["GPSLatitude"])
        if gps_info["GPSLatitudeRef"] != "N":
            lat = -lat

        lon = convert_to_degrees(gps_info["GPSLongitude"])
        if gps_info["GPSLongitudeRef"] != "E":
            lon = -lon

        return lat, lon
    except KeyError:
        return None  # Missing latitude/longitude


def reverse_geocode(lat, lon):
    """Get human-readable location from latitude & longitude."""
    geolocator = Nominatim(user_agent="image_metadata_app")
    location = geolocator.reverse((lat, lon), language="en")
    return location.address if location else None


if __name__ == "__main__":
    image_path = "informationofimage/sample.jpg"
    coords = get_gps_coordinates(image_path)

    if coords:
        lat, lon = coords
        print(f"✅ Latitude: {lat}, Longitude: {lon}")

        address = reverse_geocode(lat, lon)
        if address:
            print(f"📍 Location: {address}")
        else:
            print("⚠️ Unable to find location for these coordinates.")
    else:
        print("⚠️ No GPS coordinates found")
