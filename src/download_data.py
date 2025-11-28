import os
import requests
import zipfile
import io
import shutil

def download_data():
    DATA_DIR = "data"
    os.makedirs(DATA_DIR, exist_ok=True)

    url = "https://github.com/SkillCorner/opendata/archive/refs/heads/master.zip"
    print(f"Downloading data from {url}...")
    
    try:
        r = requests.get(url)
        r.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error downloading data: {e}")
        return

    print("Extracting data...")
    try:
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            # Extract to a temporary directory inside data
            temp_extract_path = os.path.join(DATA_DIR, "temp_extract")
            z.extractall(temp_extract_path)
            
            # The zip contains a root folder like 'opendata-master'
            root_folder = os.listdir(temp_extract_path)[0]
            
            # Function to move folder contents
            def move_contents(src_folder, dest_folder):
                if not os.path.exists(src_folder):
                    print(f"Source folder {src_folder} does not exist.")
                    return
                
                os.makedirs(dest_folder, exist_ok=True)
                for item in os.listdir(src_folder):
                    s = os.path.join(src_folder, item)
                    d = os.path.join(dest_folder, item)
                    if os.path.exists(d):
                         if os.path.isdir(d):
                             shutil.rmtree(d)
                         else:
                             os.remove(d)
                    shutil.move(s, d)
                print(f"Contents of {src_folder} moved to {dest_folder}")

            # Move 'data' folder
            source_data_path = os.path.join(temp_extract_path, root_folder, "data")
            move_contents(source_data_path, DATA_DIR)

            # Move 'resources' folder
            source_resources_path = os.path.join(temp_extract_path, root_folder, "resources")
            RESOURCES_DIR = "resources"
            move_contents(source_resources_path, RESOURCES_DIR)

            # Cleanup
            shutil.rmtree(temp_extract_path)

    except Exception as e:
        print(f"Error extracting data: {e}")

if __name__ == "__main__":
    download_data()
