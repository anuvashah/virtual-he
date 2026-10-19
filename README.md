# Virtual H&E Staining

Hematoxylin and eosin (H&E) staining is the most widely used tissue staining practice in pathology. However, H&E staining is destructive and restricts further same-sample assays. In contrast, autofluorescence (AF) imaging is label-free and non-destructive, but lacks the color contrast and nuclear delineation H&E provides. This project evaluated the feasibility of generating biologically accurate virtually stained colon H&E patches from corresponding AF images.

## Overview

AF whole-slide scans were separated into individual sections using QuPath GeoJSON masks, then co-registered to H&E-stained scans of the same colon tissue sections using [VALIS](https://github.com/MathOnco/valis), producing pixel-aligned AF/H&E pairs. The aligned pairs were tiled into patches and used to train and compare four image-to-image translation architectures:

* **U-Net:** direct supervised regression with an MSE loss.
* **pix2pix:** conditional GAN with a PatchGAN discriminator and paired L1 supervision.
* **CycleGAN:** dual ResNet generators trained with adversarial, cycle-consistency, and nuclei-density losses.
* **Latent diffusion model:** conditional U-Net denoiser operating on AF-conditioned latents from a frozen VAE (DDPM training, DDIM sampling).

All models were trained for 100 epochs on the same 48,777 training patch pairs, validated on 5,419 pairs, and tested on 16,406 pairs. Train, validation, and test splits were made at the tissue section level to prevent leakage.

## Evaluation

Pixel-level accuracy was measured with SSIM and PSNR against the held-out test patches. Biological fidelity was measured with HoVer-Net (nucleus detection and classification) and UNI2-h, a pathology foundation model, for embedding comparison (cosine similarity and Fréchet distance).

## Results

| Model | SSIM | PSNR (dB) | Nuclei count ratio | Class dist. L1 | UNI2-h cosine similarity |
|---|---|---|---|---|---|
| U-Net | 0.35 | 15.17 | 0.301 | 0.311 | 0.074 |
| pix2pix | 0.26 | 13.25 | 0.799 | 0.172 | 0.355 |
| CycleGAN | 0.21 | 14.18 | 0.972 | 0.119 | 0.504 |
| Latent diffusion | 0.18 | 13.45 | 1.018 | 0.365 | 0.163 |

The pixel-level and biological metrics ranked the models inversely. U-Net scored highest on SSIM and PSNR but recovered only 30% of nuclei, while CycleGAN scored lower on pixel-level metrics but best on every biological fidelity metric. The latent diffusion model, hypothesized to perform best, performed worst overall, limited by the reconstruction quality of its frozen VAE (0.71 SSIM). For reference, the cosine similarity between two unrelated real H&E patches was 0.322.

## Repository structure

```
notebooks/
  preprocessing/
    af_splitting.ipynb     splits AF scans into per-section crops using QuPath GeoJSON masks
    valis_reg.ipynb        VALIS co-registration of AF and H&E
    patch_dataset.ipynb    builds the patch-level training dataset
    visualization.ipynb    side-by-side AF, generated H&E, and real H&E comparison grids
  unet/          U-Net training and inference
  pix2pix/       pix2pix training and inference
  cyclegan/      CycleGAN training and inference
  latentdiff/    latent diffusion training and sampling
  evals/
    hovernet.ipynb   nucleus detection and classification metrics
    UNI2-h.ipynb     embedding similarity metrics
utils/
  dataset.py       paired AF/H&E dataset
  dataloaders.py   shared dataloader and pairing logic
```

## Data

Whole-slide images, registered outputs, and patch datasets are not included in this repository because of their size and are excluded through `.gitignore`. The preprocessing notebooks document how the paired patches were produced. The model notebooks expect a `data/` directory (not tracked) containing the paired patches. See the individual notebooks for the expected subfolder structure.

## Requirements

PyTorch, torchvision, torchmetrics, tifffile, zarr, valis-wsi, opencv-python, geopandas, and shapely. See the import cells of each notebook for the full list.
