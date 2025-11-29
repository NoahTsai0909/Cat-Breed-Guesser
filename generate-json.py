import os
import json

# Paths
ASSETS_DIR = "game-assets"  # folder containing 30 breed folders
OUTPUT_JSON = "data.json"   # output JSON file

data = []

# Loop through each breed folder
for breed in os.listdir(ASSETS_DIR):
    breed_path = os.path.join(ASSETS_DIR, breed)
    if not os.path.isdir(breed_path):
        continue

    for img_file in os.listdir(breed_path):
        if img_file.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
            # Save relative path and breed
            data.append({
                "src": f"{breed}/{img_file}",
                "breed": breed
            })

# Write to JSON
with open(OUTPUT_JSON, "w") as f:
    json.dump(data, f, indent=2)

print(f"Generated {len(data)} entries in {OUTPUT_JSON}")
