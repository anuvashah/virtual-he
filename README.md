# Virtual H&E Staining

Hematoxylin and eosin (H&E) staining is the most widely used tissue staining practice in pathology. However, H&E staining is destructive and restricts further same-sample assays. In contrast, autofluorescence (AF) imaging is label-free and non-destructive, but lacks the color contrast and nuclear delineation H&E provides. This project evaluated the feasibility of generating biologically accurate virtually stained colon H&E patches from corresponding autofluorescence images.

## Overview

Autofluorescence (AF) whole-slide scans are co-registered to real hematoxylin and eosin (H&E) stained slides using VALIS (https://github.com/MathOnco/valis), producing pixel-aligned AF/H&E pairs. These aligned pairs are split into patches and used to train and compare four image-to-image translation architectures for virtual staining:

- U-Net - direct supervised regression (MSE loss)
- pix2pix - conditional GAN with paired L1 supervision
- CycleGAN - dual-generator adversarial + cycle-consistency setup, augmented with direct paired supervision to correct cross-modality intensity mapping errors
- Latent diffusion model - frozen VAE and conditional U-Net denoiser, AF-conditioned latent diffusion (DDPM training, DDIM sampling) 

Models were evaluated on SSIM and PSNR against held-out test patches for pixel-level accuracy. Biological fidelity was assessed using HoVer-Net for nucleus detection and classification, and UNI2-h, a pathology foundation model, for embedding comparison.

## Repo structure

notebooks/          unet.ipynb, pix2pix.ipynb, cyclegan.ipynb - model training and evaluation
af_splitting.ipynb  splits AF whole-slide scans into per-sample crops using QuPath GeoJSON masks
valis_reg.ipynb     VALIS co-registration of AF, H&E, and EI
patch_dataset.ipynb builds the patch-level training dataset from registered images
utils/              dataset.py, dataloaders.py - shared dataset and pairing logic

## Data

Whole-slide images, registered outputs, and patch datasets are not included in this repo due to size and are excluded via .gitignore. Notebooks expect a data/ directory (not tracked) containing the raw and registered imagery - see individual notebooks for expected subfolder structure.

## Requirements

PyTorch, torchvision, torchmetrics, tifffile, zarr, valis-wsi, opencv-python, geopandas, shapely. See notebook import cells for the full list.
