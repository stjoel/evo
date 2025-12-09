#!/bin/bash
#SBATCH --job-name=evo_main
#SBATCH --output=output/evo_main-%j.out
#SBATCH --error=output/evo_main-%j.err
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=02:00:00


# Optional: activate a virtual environment if present
if [ -f .venv/bin/activate ]; then
  source .venv/bin/activate
fi


# Run the Python script
uv run ./main.py
