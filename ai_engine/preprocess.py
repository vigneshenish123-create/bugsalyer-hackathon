import numpy as np
# import rasterio
# import cv2

def calculate_ndvi(red_band, nir_band):
    """
    Calculate NDVI from Red and NIR bands.
    NDVI = (NIR - Red) / (NIR + Red)
    """
    numerator = nir_band - red_band
    denominator = nir_band + red_band
    # Avoid division by zero
    ndvi = np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator!=0)
    return ndvi

def resize_image(image, target_size=(256, 256)):
    # Sentinel/Drone images might be large
    # placeholder
    return image
