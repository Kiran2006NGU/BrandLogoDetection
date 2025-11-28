import cv2
import os

def load_logos(folder_path):
    logos = {}

    for filename in os.listdir(folder_path):
        if filename.endswith(".png") or filename.endswith(".jpg"):
            brand_name = filename.split(".")[0]   # nike.png → nike

            # Load in COLOR (not grayscale)
            img = cv2.imread(os.path.join(folder_path, filename), cv2.IMREAD_COLOR)

            if img is None:
                print(f"Error loading image: {filename}")
                continue

            logos[brand_name] = img

    return logos


def extract_features(logos):
    orb = cv2.ORB_create(nfeatures=1500)
    logo_features = {}

    for brand, img in logos.items():
        keypoints, descriptors = orb.detectAndCompute(img, None)

        if descriptors is None:
            print(f"⚠ No features found for {brand}. Try another logo image.")
            continue

        logo_features[brand] = {
            "keypoints": keypoints,
            "descriptors": descriptors,
            "image": img
        }

        print(f"Extracted {len(keypoints)} features for {brand}")

    return logo_features


if __name__ == "__main__":
    folder = "../logos"    # adjust path if needed

    logos = load_logos(folder)
    features = extract_features(logos)

    print("\nFinished extracting features for all logos.")
