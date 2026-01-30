import torch
import torch.nn as nn

class CropHealthModel(nn.Module):
    def __init__(self, num_classes=4):
        # Classes: Healthy, Disease, Nutrient Deficient, Water Stress
        super(CropHealthModel, self).__init__()
        # Simple CNN for demo
        self.conv1 = nn.Conv2d(3, 16, kernel_size=3, padding=1)
        self.relu = nn.ReLU()
        self.pool = nn.MaxPool2d(2, 2)
        self.conv2 = nn.Conv2d(16, 32, kernel_size=3, padding=1)
        self.fc1 = nn.Linear(32 * 64 * 64, 128) # assuming 256x256 input
        self.fc2 = nn.Linear(128, num_classes)

    def forward(self, x):
        x = self.pool(self.relu(self.conv1(x)))
        x = self.pool(self.relu(self.conv2(x)))
        x = x.view(-1, 32 * 64 * 64)
        x = self.relu(self.fc1(x))
        x = self.fc2(x)
        return x

def load_model(path):
    model = CropHealthModel()
    # model.load_state_dict(torch.load(path))
    model.eval()
    return model
