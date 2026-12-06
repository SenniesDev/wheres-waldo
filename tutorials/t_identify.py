import matplotlib.pyplot as plt 
import numpy as np 
import cv2 

### Gauss, derivative of gauss function

def g(x, sigma):
    p = 1/(np.sqrt(2 * np.pi) * sigma)
    exp = -(x**2 / (2 * sigma**2))
    return p * np.e**(exp)

def gdx(x, sigma):
    p = -x/(np.sqrt(2 * np.pi) * (sigma**3))
    exp = -(x**2 / (2 * sigma**2))
    return p * np.e**(exp)


### Gaussian convolution kernels

def gauss(sigma):
    extent = int(np.ceil(3*sigma))
    krnl_size = 2 * extent + 1
    krnl = np.zeros(krnl_size)
    for i in range(0, krnl_size):
        krnl[i] = g(i - extent, sigma)
    krnl /= np.sum(krnl)
    krnl = np.expand_dims(krnl, axis=0)
    return np.fliplr(krnl) 

def gaussdx(sigma):
    extent = int(np.ceil(3*sigma))
    krnl_size = 2 * extent + 1
    krnl = np.zeros(krnl_size)
    for i in range(0, krnl_size):
        krnl[i] = gdx(i - extent, sigma)
    krnl /= np.sum(np.abs(krnl))
    krnl = np.expand_dims(krnl, axis=0)
    return np.fliplr(krnl)


### Partial derivatives of image

def getDerivatives(im, sigma=1):
    G = gauss(sigma)
    D = gaussdx(sigma)
    Gt, Dt = G.T, D.T
    I = I.astype(np.float32)

    # Ix = I * Gt * D (derivative w.r.t. X)
    Ix = cv2.filter2D(src=I, ddepth=-1, kernel=Gt)
    Ix = cv2.filter2D(src=Ix, ddepth=-1, kernel=D)

    # Iy = I * G * Dt (derivative w.r.t. Y)
    Iy = cv2.filter2D(src=I, ddepth=-1, kernel=G)
    Iy = cv2.filter2D(src=Iy, ddepth=-1, kernel=Dt)

    return Ix, Iy


## Distance 

def getHellingerDistance(h1, h2):
    return np.sqrt(0.5 * np.sum((np.sqrt(h1) - np.sqrt(h2))**2))


# Color histogram for image

def getColorHistogram(im, n_bins=8):
    # one row per pixel
    resized = im.reshape(-1, 3).astype(np.int64)

    # bin index per RGB channel
    idx = flat * n_bins // 256

    # combine into flat value
    flat = (idx[:, 0] * n_bins + idx[:, 1]) * n_bins + idx[:, 2]

    # counting combined bins 
    hist = np.bincount(flat, minlength=n_bins**3).astype(float)

    # normalize
    hist /= hist.sum()

    # resize into 3D matrix
    hist = hist.reshape(n_bins, n_bins, n_bins)

    return hist

def getGradientMagnitude(im, sigma=1):
    Ix, Iy = getDerivatives(im, sigma=sigma)
    magnitudes = np.sqrt(np.square(Ix) + np.square(Iy))
    angles = np.arctan2(Iy, Ix)
    return magnitudes, angles, Ix, Iy

#def getGradientFeatureHistogram(im, sigma=1):
