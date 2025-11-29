import os
import random
import shutil

SOURCE_DIR = "cat-breed-images"
DEST_DIR = "game-assets"

NUM_BREEDS = 30
IMAGES_PER_BREED = 10

def main():
    # Get all breed folders plus count their images
    all_breeds = []
    for breed in os.listdir(SOURCE_DIR):
        path = os.path.join(SOURCE_DIR, breed)
        if not os.path.isdir(path):
            continue
        
        images = [
            f for f in os.listdir(path)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]
        
        if len(images) >= IMAGES_PER_BREED:
            all_breeds.append((breed, images))
    
    print(f"Breeds with >= {IMAGES_PER_BREED} images: {len(all_breeds)}")

    if len(all_breeds) < NUM_BREEDS:
        print(f"ERROR: Only {len(all_breeds)} breeds have enough images.")
        print("Reduce NUM_BREEDS or add more images.")
        return

    # Randomly pick 30 valid breeds
    selected = random.sample(all_breeds, NUM_BREEDS)

    print("Selected breeds:")
    for breed, _ in selected:
        print(" -", breed)

    os.makedirs(DEST_DIR, exist_ok=True)

    # Copy images
    for breed, images in selected:
        dest = os.path.join(DEST_DIR, breed)
        os.makedirs(dest, exist_ok=True)
        
        sample_imgs = random.sample(images, IMAGES_PER_BREED)

        for img in sample_imgs:
            shutil.copyfile(
                os.path.join(SOURCE_DIR, breed, img),
                os.path.join(dest, img)
            )

        print(f"Copied 10 images for {breed}")

    print("\nDone! All assets ready in:", DEST_DIR)

if __name__ == "__main__":
    main()
