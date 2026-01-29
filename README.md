# Apptainer: Portable PyTorch + CUDA Containers for HPC

Run PyTorch and CUDA workloads on HPC clusters using Apptainer (formerly Singularity) containers—no admin privileges required. This guide shows how to fetch an NVIDIA container with pre-installed PyTorch, all NVIDIA header files, **flash-attn**, and **transformer-engine**. You'll learn to install additional packages (exemplified with the **Evo 2** genome model), manage dependencies, and integrate with Slurm job schedulers.

---
### 1. What Apptainer Does

Apptainer provides an isolated Linux environment that contains:

  * A complete **Python installation**
  * NVIDIA's **GPU-enabled PyTorch stack**
  * **CUDA runtime libraries**
  * **Transformer Engine**, **flash-attn**, and dependencies

The cluster still provides **GPU hardware and drivers**, while the container supplies the correct **user-space CUDA and Python runtime**. This means you can run GPU workloads without needing admin privileges to install system-level dependencies.

> You do not need to use a virtual environment inside the apptainer, unless you want to maintain different projects with different dependencies.

### 2. Pulling the NVIDIA PyTorch Container

Run this once:

```bash
apptainer pull nvidia-pytorch.sif docker://nvcr.io/nvidia/pytorch:25.11-py3
```

This downloads a self-contained environment that contain NVIDIA's GPU-enabled PyTorch stack

-----

### 3. Running an Interactive Shell Inside the Container

To verify that you are inside the container:

```bash
apptainer shell --nv nvidia-pytorch.sif
```

To verify:

```bash
which python
cat /etc/os-release
python3 -V
```

All results should correspond to the **container’s environment**, not your host system or your virtual environment.

Exit the container with:

```bash
exit
```

-----

### 4. Opening the Container and Installing Python Packages

The fetched container is read-only, so to install any packages long term (not installing temporarily everytime we execute a python script inside the conainter), we need to create our own sandbox copy

```bash
apptainer build --sandbox my-nvidia-pytorch-evo2/ nvidia-pytorch.sif
```

Then you can reference your new sandbox container and install your python package using package manager of choice.

Here we install the genome model package **Evo 2**
```bash
apptainer exec --nv my-nvidia-pytorch-evo2/ pip install evo2
```

> Packages install inside the container’s Python, **not on your host**.
> You do not need to uninstall anything from your host virtual environment.

When you have installed all your packages, you can convert your writable sandbox folder back into a compressed, read-only `.sif` container file.
```bash
apptainer build my-nvidia-pytorch-evo2.sif my-nvidia-pytorch-evo2/
```
-----

### 5. Running Python Inside the Container

To run any Python command in the container:

```bash
apptainer exec --nv my-nvidia-pytorch-evo2.sif python3 script.py
```

This ensures:

  * CUDA is correctly forwarded
  * Container Python is used
  * GPU extensions like `flash-attn` load properly

-----

### 6. Checking GPU Access Inside the Container

The recommended check:

```bash
apptainer exec --nv my-nvidia-pytorch-evo.sif python3 -c "import torch; print(torch.cuda.is_available())"
```

If this prints `True`, the container can access the GPU.

-----

### 7. Example Slurm Job Script

```bash
#!/bin/bash
#SBATCH --job-name=my_job
#SBATCH --output=output/script-%j.out
#SBATCH --error=output/script-%j.err
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=02:00:00
#SBATCH --gpus=1

# Run script
apptainer exec --nv my-nvidia-pytorch.sif uv run ./script.py
```

**Note:**

  * Do **not** activate a host virtual environment inside this script,
  * rather create a virtual environment and activate once inside the container.
  * All code runs inside the container.

-----

### 8\. Key Points to Remember

  * Your host virtual environment is **ignored** inside the container.
  * All Python commands must run via `apptainer exec`.
  * The NVIDIA container already includes a **GPU-compatible PyTorch build**.
  * Your project directory is automatically **visible** inside the container.