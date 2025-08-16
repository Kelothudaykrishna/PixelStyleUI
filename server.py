import requests
from imgurpython import ImgurClient

client_id = '2b9c13ff6bd2474'
client_secret = 'a347cf55c619788d945811c984b713c07d9e2798'

def get_uploaded_images():
    url = "https://api.imgur.com/3/account/me/images"
    headers = {"Authorization": f"Bearer {client_secret}"}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        images = data["data"]
        image_links = [image["link"] for image in images]
        print("Uploaded Images:")
        for link in image_links:
            print(link)
        return image_links
    else:
        print("Failed to fetch images:", response.json())
        return None

# Fetch and print uploaded image links
uploaded_links = get_uploaded_images()