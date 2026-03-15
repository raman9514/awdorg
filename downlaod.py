import os
import requests
from urllib.parse import urlparse
import   json

data = [json.load(open("students.json"))]
folder = "download_images"
os.makedirs(folder, exist_ok=True)

for group in data:
    for item in group:
        url = item["student_Image"]

        # get filename from URL
        filename = os.path.basename(urlparse(url).path)
        filepath = os.path.join(folder, filename)

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"Downloaded: {filepath}")

        except Exception as e:
            print(f"Failed to download {url}: {e}")