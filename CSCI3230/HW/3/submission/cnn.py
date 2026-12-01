"""Edit this CNN. The supplied baseline runs, but is NOT translation invariant."""
import torch
from torch import nn


class CNN(nn.Module):
    def __init__(self, config):
        super().__init__()
        width = int(config.get("width", 16))
        # TODO: replace this architecture with your translation-invariant CNN.

        #V1
        # channels = (2 * width, 4 * width, 6 * width, 8 * width)
        # dilations = (1, 2, 4, 8)

        #V2
        channels = (2 * width, 4 * width, 6 * width, 8 * width)
        dilations = (1, 2, 3, 4)

        #V3
        # channels = (1 * width, 2 * width, 3 * width, 4 * width)
        # dilations = (1, 2, 3, 4)

        layers = []
        in_c = 1
        for out_c, d in zip(channels, dilations):
            layers.append(
                nn.Conv2d(
                    in_c,
                    out_c,
                    kernel_size=3,
                    padding=d,
                    dilation=d,
                    padding_mode="circular",
                    bias=False,
                )
            )
            layers.append(nn.BatchNorm2d(out_c))
            self.dropout = nn.Dropout(p=0.5)#new, to avoid overfitting
            layers.append(nn.ReLU(inplace=True))
            in_c = out_c

        self.features = nn.Sequential(*layers)
        self.classifier = nn.Linear(in_c, 10)

    def forward(self, x):
        x = self.features(x)
        x = x.mean(dim=(-2, -1))  
        return self.classifier(x)  


def build_model(config):
    # Construction only: no data access, downloads, training or checkpoint loading.
    return CNN(config)
