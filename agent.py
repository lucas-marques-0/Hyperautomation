from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch

MODEL_NAME = "Salesforce/blip-image-captioning-base"

processor = BlipProcessor.from_pretrained(MODEL_NAME)
model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME)

def analisar_arquivo(filepath):
    image = Image.open(filepath).convert("RGB")

    inputs = processor(images=image, return_tensors="pt")

    out = model.generate(**inputs, max_new_tokens=300)

    caption = processor.decode(out[0], skip_special_tokens=True)

    return caption
