import os
import shutil
import random

# --- Configuration ---
# 1. Path to where you put the unzipped folders (captured, hole, etc.)
RAW_DATA_DIR = 'raw_data'
# 2. Path to the structure your CNN expects (data/train, data/test)
OUTPUT_DATA_DIR = 'data'
# 3. Percentage of data to be used for testing (20% is standard)
TEST_SPLIT_RATIO = 0.20

# Define how the raw folders map to the final labels
# We assume 'captured' is 'no_defect' and the rest are 'defect'
CLASS_MAPPING = {
    'captured': 'no_defect',
    'hole': 'defect',
    'horizontal': 'defect',
    'verticle': 'defect'
}

def split_and_move_data():
    """Splits raw images into train and test sets and moves them to the required structure."""
    
    print(f"Starting data split process...")
    
    if not os.path.exists(RAW_DATA_DIR):
        print(f"ERROR: Raw data directory '{RAW_DATA_DIR}' not found.")
        print("Please create a folder named 'raw_data' and place your unzipped image folders inside it.")
        return

    # Create the final destination directories if they don't exist
    for split in ['train', 'test']:
        for label in ['defect', 'no_defect']:
            os.makedirs(os.path.join(OUTPUT_DATA_DIR, split, label), exist_ok=True)

    total_files_moved = 0
    
    # Loop through each raw folder (captured, hole, etc.)
    for raw_folder, final_label in CLASS_MAPPING.items():
        raw_path = os.path.join(RAW_DATA_DIR, raw_folder)
        
        if not os.path.exists(raw_path):
            print(f"Skipping raw folder '{raw_folder}': Not found.")
            continue
            
        # Get all image files in the raw folder
        image_files = [f for f in os.listdir(raw_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        if not image_files:
            print(f"Warning: No images found in '{raw_folder}'.")
            continue
            
        # Shuffle files and calculate split index
        random.shuffle(image_files)
        test_count = int(len(image_files) * TEST_SPLIT_RATIO)
        train_files = image_files[test_count:]
        test_files = image_files[:test_count]

        print(f"\nProcessing '{raw_folder}' ({len(image_files)} images total):")
        print(f"  Moving {len(train_files)} to train/{final_label}")
        print(f"  Moving {len(test_files)} to test/{final_label}")

        # Move training files
        for filename in train_files:
            src = os.path.join(raw_path, filename)
            dst = os.path.join(OUTPUT_DATA_DIR, 'train', final_label, filename)
            shutil.copy(src, dst)
            total_files_moved += 1

        # Move testing files
        for filename in test_files:
            src = os.path.join(raw_path, filename)
            dst = os.path.join(OUTPUT_DATA_DIR, 'test', final_label, filename)
            shutil.copy(src, dst)
            total_files_moved += 1
            
    print(f"\n--- Data Split Complete! Total files moved: {total_files_moved} ---")
    print("You can now run 'python defect_detection_cnn.py'")

if __name__ == "__main__":
    split_and_move_data()

