#!/bin/bash
#SBATCH --job-name=evo_main
#SBATCH --output=output/evo_main-%j.out
#SBATCH --error=output/evo_main-%j.err
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --gpus=1

# Install deps (only needed the first time)
# apptainer exec --nv --writable-tmpfs evo2-container.sif pip install .
  
# Run
apptainer exec --nv evo2-container.sif python3 -s main.py