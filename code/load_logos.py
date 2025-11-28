import cv2
import os

def load_logos(folder_path):
    logos = {}

    for filename in os.listdir(folder_path):
        if filename.endswith(".png") or filename.endswith(".jpg"):
            brand_name = filename.split(".")[0]   # nike.png → nike
            
            # Load logo in COLOR (not grayscale)
            img = cv2.imread(os.path.join(folder_path, filename), cv2.IMREAD_COLOR)

            if img is None:
                print(f"Error loading image: {filename}")
                continue

            logos[brand_name] = img
            print(f"Loaded logo: {brand_name}")

    return logos


if __name__ == "__main__":
    folder = r"C:\PROJECT 2.0\DAA 25-26\BrandLogoDetection\logos"
    loaded = load_logos(folder)
    print("Total logos loaded:", len(loaded))

