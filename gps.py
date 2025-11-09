from PIL import Image
import PIL.ExifTags
from gmplot import gmplot
from geopy.geocoders import Nominatim
import webbrowser

# Safe converter for IFDRational -> float
def safe_float(rational):
    try:
        return rational.numerator / rational.denominator if rational.denominator != 0 else 0
    except AttributeError:
        return float(rational)

# Function: Convert DMS to decimal
def dms_to_decimal(dms):
    d, m, s = dms
    return safe_float(d) + safe_float(m)/60 + safe_float(s)/3600

# Load image
image = Image.open('informationofimage/sample1.jpg')

# Extract EXIF metadata
exif = {
    PIL.ExifTags.TAGS[k]: v
    for k, v in image._getexif().items()
    if k in PIL.ExifTags.TAGS
}

# Extract GPS data safely
gps_info = exif.get("GPSInfo")
if gps_info:
    try:
        north = gps_info[2]  # Latitude DMS
        east = gps_info[4]   # Longitude DMS
        lat_ref = gps_info[1]
        lon_ref = gps_info[3]

        # Convert to decimal degrees
        lat = dms_to_decimal(north)
        if lat_ref != "N":
            lat = -lat

        lng = dms_to_decimal(east)
        if lon_ref != "E":
            lng = -lng

        print(f"✅ Coordinates extracted: {lat}, {lng}")

        # Plot on map
        gmap = gmplot.GoogleMapPlotter(lat, lng, 12)
        gmap.marker(lat, lng, "cornflowerblue")
        gmap.draw("location.html")

        # Reverse geocoding
        geoLoc = Nominatim(user_agent="GetLoc")
        location = geoLoc.reverse((lat, lng))

        if location:
            print("✅ Address:", location.address)
        else:
            print("⚠️ No address found for these coordinates")

        # Open in browser
        webbrowser.open("location.html", new=2)

    except Exception as e:
        print(f"⚠️ Could not decode GPS data properly: {e}")
else:
    print("⚠️ No GPS metadata found in this image.")
