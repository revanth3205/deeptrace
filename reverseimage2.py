import os
import requests
from serpapi import GoogleSearch

# --- CONFIGURATION ---
SERP_API_KEY = "676f1b7958d9a4a202841590d56e07cb72a77aa2ce220958f0e26ae990872ef5Y"         # Replace with your SerpApi key
INPUT_IMAGE_PATH = "informationofimage/image.jpg"       # Replace with your local image path
OUTPUT_DIR = "results"                    # Folder to save output images

# --- STEP 1: Upload image to SerpApi (hosted temporarily) ---
params = {
    "engine": "google_reverse_image",
    "api_key": SERP_API_KEY,
    "image_content": open(INPUT_IMAGE_PATH, "rb").read()  # binary upload
}

# --- STEP 2: Perform reverse image search ---
search = GoogleSearch(params)
results = search.get_dict()

# --- STEP 3: Extract visually similar images ---
visual_matches = results.get("visual_matches", [])

if not visual_matches:
    print("❌ No visual matches found.")
    exit()

# --- STEP 4: Create output folder if it doesn't exist ---
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- STEP 5: Download first 5 visually similar images as jpg files ---
for i, match in enumerate(visual_matches[:5]):  # limit to first 5 matches
    img_url = match.get("thumbnail")
    if not img_url:
        continue

    img_data = requests.get(img_url).content
    out_path = os.path.join(OUTPUT_DIR, f"match_{i+1}.jpg")
    with open(out_path, "wb") as f:
        f.write(img_data)
    print(f"✅ Saved: {out_path}")

print("\n🧩 Reverse image search complete!")
