import cv2

import os
from realesrgan import RealESRGANer
from basicsr.archs.rrdbnet_arch import RRDBNet
import torch


# Load model once
def load_model():
    model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64,
                    num_block=23, num_grow_ch=32, scale=4)

    upsampler = RealESRGANer(
        scale=4,
        model_path='models/realesrgan/RealESRGAN_x4plus.pth',
        model=model,
        tile=0,
        tile_pad=10,
        pre_pad=0,
        half=False,
        device=torch.device('cpu')
    )

    return upsampler


# Load once globally
upsampler = load_model()


def enhance_image(input_path, output_path):
    img = cv2.imread(input_path, cv2.IMREAD_COLOR)

    output, _ = upsampler.enhance(img, outscale=2)

    cv2.imwrite(output_path, output)