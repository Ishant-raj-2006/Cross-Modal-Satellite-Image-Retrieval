from PIL import Image
import torch
import torchvision.models as models
import torchvision.transforms as transforms
import numpy as np

# Load Pretrained ResNet50 Model
model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)

# Remove Classification Layer
model = torch.nn.Sequential(*list(model.children())[:-1])

# Evaluation Mode
model.eval()

# Image Transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def extract_features(image_path):
    """
    Extract feature vector from an image using ResNet50.
    """

    image = Image.open(image_path).convert("RGB")

    image = transform(image)

    image = image.unsqueeze(0)

    with torch.no_grad():
        features = model(image)

    features = features.squeeze().numpy()

    return features