from transformers import AutoImageProcessor, ResNetForImageClassification
import torch
from PIL import Image
import requests
from io import BytesIO

processor = AutoImageProcessor.from_pretrained("microsoft/resnet-50")
model = ResNetForImageClassification.from_pretrained("microsoft/resnet-50")

def label_image(image_url):
  # image_url = "https://images.pexels.com/photos/417074/pexels-photo-417074.jpeg?cs=srgb&dl=pexels-souvenirpixels-417074.jpg"
  response = requests.get(image_url, stream=True)
  response.raise_for_status()
  image = Image.open(BytesIO(response.content))

  inputs = processor(image, return_tensors="pt")

  with torch.no_grad():
      logits = model(**inputs).logits

  predicted_label = logits.argmax(-1).item()
  return (model.config.id2label[predicted_label])