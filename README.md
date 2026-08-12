# Virtual H&E Staining

When doctors need to diagnose diseases like cancer from a tissue sample, they typically rely on a slow, decades-old chemical staining process that uses up part of the sample in order to make it visible under a microscope. This project trains AI models to instantly generate that same clear, colorful stained image from a faster, non-destructive scan instead - a step toward quicker diagnoses and better-preserved tissue for further testing.

## Overview

Autofluorescence (AF) whole-slide scans are co-registered to real hematoxylin and eosin (H&E) stained slides using VALIS (https://github.com/MathOnco/valis), producing pixel-aligned AF/H&E pairs. A second imaging modality (EI) is co-registered into the same pipeline. These aligned pairs are split into patches and used to train and compare three image-to-image translation architectures for virtual staining:

- U-Net - direct supervised regression (MSE loss)
- pix2pix - conditional GAN with paired L1 supervision
- CycleGAN - dual-generator adversarial + cycle-consistency setup, augmented with direct paired supervision to correct cross-modality intensity mapping errors

All three are evaluated on SSIM, PSNR, and FID against held-out test patches.

## Repo structure

notebooks/          unet.ipynb, pix2pix.ipynb, cyclegan.ipynb - model training and evaluation
af_splitting.ipynb  splits AF whole-slide scans into per-sample crops using QuPath GeoJSON masks
ei_splitting.ipynb  same, for the EI modality
valis_reg.ipynb     VALIS co-registration of AF, H&E, and EI
patch_dataset.ipynb builds the patch-level training dataset from registered images
utils/              dataset.py, dataloaders.py - shared dataset and pairing logic

## Data

Whole-slide images, registered outputs, and patch datasets are not included in this repo due to size and are excluded via .gitignore. Notebooks expect a data/ directory (not tracked) containing the raw and registered imagery - see individual notebooks for expected subfolder structure.

## Requirements

PyTorch, torchvision, torchmetrics, tifffile, zarr, valis-wsi, opencv-python, geopandas, shapely. See notebook import cells for the full list.
