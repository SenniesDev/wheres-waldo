from PIL import ImageGrab 
from matplotlib import pyplot as plt 
import os

SCREEN_OFFSET_X = 1920

def capture_fullscreen():
    """
    Capture a fullscreen picture of the screen
    """

    # Capture fullscreen image
    screenshot = ImageGrab.grab(bbox=(0+SCREEN_OFFSET_X, 0, 100+SCREEN_OFFSET_X, 200)) 

    # Show the image
    plt.imshow(screenshot)
    plt.show()

capture_fullscreen()