import os
import zipfile
import shutil
from kaggle.api.kaggle_api_extended import KaggleApi

# Dataset: PlantVillage (contains many plants). We'll extract Apple folders.
DATASET = "emmarex/plantdisease"
TARGET_DIR = "dataset"

def ensure_kaggle_json():
    kaggle_dir = os.path.expanduser("~/.kaggle")
    kaggle_json = os.path.join(kaggle_dir, "kaggle.json")
    if not os.path.exists(kaggle_json):
        print("\n⚠️  Kaggle API key not found.")
        print("To fix:")
        print("1) Go to https://www.kaggle.com -> Profile -> Account.")
        print("2) Create new API token and download kaggle.json.")
        print(f"3) Move kaggle.json to {kaggle_json}")
        exit(1)

def download_and_extract():
    api = KaggleApi()
    api.authenticate()
    print("✅ Authenticated with Kaggle")

    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)

    print("📦 Downloading PlantVillage dataset from Kaggle...")
    api.dataset_download_files(DATASET, path=".", unzip=False)
    print("✅ Download complete: plantdisease.zip")

    zip_path = "plantdisease.zip"
    print("📂 Extracting Apple leaf images only...")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        for f in zip_ref.namelist():
            # only extract files that are under PlantVillage/Apple___*
            if f.startswith("PlantVillage/Apple___"):
                zip_ref.extract(f, ".")
    print("✅ Extraction complete.")

    src_root = "PlantVillage"
    if os.path.exists(src_root):
        for folder in os.listdir(src_root):
            if folder.startswith("Apple___"):
                src = os.path.join(src_root, folder)
                dst = os.path.join(TARGET_DIR, folder)
                if os.path.exists(dst):
                    shutil.rmtree(dst)
                shutil.move(src, dst)
        shutil.rmtree(src_root)

    print(f"✅ Dataset ready inside: {TARGET_DIR}/")

if __name__ == "__main__":
    ensure_kaggle_json()
    download_and_extract()
