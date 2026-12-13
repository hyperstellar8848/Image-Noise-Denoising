
# Image Noise & Denoising

A Python-based image processing application that demonstrates six different types of image noise and applies suitable denoising filters through a graphical interface.

## Features

- Load images through a GUI.
- Generate six types of noise:
  - Gaussian
  - Rayleigh
  - Gamma
  - Exponential
  - Uniform
  - Salt & Pepper (Impulse)
- Apply noise-specific denoising filters.
- Compare original, noisy, and denoised images.
- Save processed images automatically.

## Technologies

- Python
- OpenCV
- NumPy
- Tkinter
- Pillow

## Denoising Methods

| Noise Type | Denoising Filter |
|---|---|
| Gaussian | Gaussian Blur |
| Salt & Pepper | Median Filter |
| Rayleigh | Bilateral Filter |
| Gamma | Bilateral Filter |
| Exponential | Bilateral Filter |
| Uniform | Bilateral Filter |

## Original Picture
<img src="Original_Picture.jpg" width=400>

## Results

### Gaussian
| Noisy | Denoised |
|---|---|
| ![Gaussian Noise](noise_gaussian.png) | ![Gaussian Denoised](denoised_gaussian.png) |

### Rayleigh
| Noisy | Denoised |
|---|---|
| ![Rayleigh Noise](noise_rayleigh.png) | ![Rayleigh Denoised](denoised_rayleigh.png) |

### Gamma
| Noisy | Denoised |
|---|---|
| ![Gamma Noise](noise_gamma.png) | ![Gamma Denoised](denoised_gamma.png) |

### Exponential
| Noisy | Denoised |
|---|---|
| ![Exponential Noise](noise_exponential.png) | ![Exponential Denoised](denoised_exponential.png) |

### Uniform
| Noisy | Denoised |
|---|---|
| ![Uniform Noise](noise_uniform.png) | ![Uniform Denoised](denoised_uniform.png) |

### Salt & Pepper
| Noisy | Denoised |
|---|---|
| ![Impulse Noise](noise_impulse.png) | ![Impulse Denoised](denoised_impulse.png) |

## Installation

Install the required dependencies:

```bash
pip install numpy opencv-python pillow
```

## Usage

Run the Python application:

```bash
python your_script.py
```

1. Load an image.
2. Select a noise type.
3. Click **Add Noise**.
4. Click **Denoise**.
5. Save the results.

---

**Project:** Computer Vision – Image Noise & Denoising
