#!/bin/bash
#SBATCH --job-name=jupyter
#SBATCH --partition=h200_preemptable
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=60:00:00
#SBATCH --output=jupyter-%j.out

source /dartfs/rc/nosnapshots/V/VaickusL-nb/EDIT_Interns_2026/users/anuva_shah/anaconda3/etc/profile.d/conda.sh
conda activate base

echo "Node: $(hostname)"
echo "Python: $(which python)"
echo "Jupyter: $(which jupyter)"
echo "Starting Jupyter..."

jupyter lab --no-browser --ip=0.0.0.0 --port=8888
