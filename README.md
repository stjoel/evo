This technical guide is well-suited for Markdown, using headings, lists, and code blocks for clarity. I've formatted the text below.

## 🚀 Running Evo2 with Apptainer on an HPC Cluster

This guide explains how to run **Evo2**, **flash-attn**, and **transformer-engine** on a cluster that uses CUDA 12.7, by using an Apptainer container. It focuses on how the container environment works and how to run your Python code inside it.

-----

### 1\. What Apptainer Does

Apptainer (formerly Singularity) provides an isolated Linux environment that contains:

  * A complete **Python installation**
  * NVIDIA’s **GPU-enabled PyTorch stack**
  * **CUDA runtime libraries**
  * **Transformer Engine** and compatible dependencies

The cluster still provides **GPU hardware and drivers**, while the container supplies the correct **user-space CUDA and Python runtime**.

> Your host virtual environment is **not used** inside the container.

-----

### 2\. Pulling the NVIDIA PyTorch Container

Run this once:

```bash
apptainer pull nvidia-pytorch.sif docker://nvcr.io/nvidia/pytorch:24.01-py3
```

This downloads a self-contained environment that already supports `flash-attn` and `transformer-engine`.

-----

### 3\. Running an Interactive Shell Inside the Container

To verify that you are inside the container:

```bash
apptainer shell --nv nvidia-pytorch.sif
```

Your prompt will change, typically to:

```
Singularity>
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

### 4\. Installing Python Packages Inside the Container

Install your project dependencies using:

```bash
apptainer exec --nv nvidia-pytorch.sif uv pip install .
```

or install individual packages:

```bash
apptainer exec --nv nvidia-pytorch.sif uv pip install evo2 flash-attn
```

> Packages install inside the container’s Python, **not on your host**.
> You do not need to uninstall anything from your host virtual environment.

-----

### 5\. Running Python Inside the Container

To run any Python command in the container:

```bash
apptainer exec --nv nvidia-pytorch.sif python3 script.py
```

To run your main Evo2 script with `uv`:

```bash
apptainer exec --nv nvidia-pytorch.sif uv run ./main.py
```

This ensures:

  * CUDA is correctly forwarded
  * Container Python is used
  * GPU extensions like `flash-attn` load properly

-----

### 6\. Checking GPU Access Inside the Container

The recommended check:

```bash
apptainer exec --nv nvidia-pytorch.sif python3 -c "import torch; print(torch.cuda.is_available())"
```

If this prints `True`, the container can access the GPU.

-----

### 7\. Example Slurm Job Script

```bash
#!/bin/bash
#SBATCH --job-name=evo_main
#SBATCH --output=output/evo_main-%j.out
#SBATCH --error=output/evo_main-%j.err
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --gpus=1

# Check that CUDA works inside the container
apptainer exec --nv nvidia-pytorch.sif python3 -c "import torch; print(torch.cuda.is_available())"

# Run the Evo2 project
apptainer exec --nv nvidia-pytorch.sif uv run ./main.py 2>&1 | tee ninja_build.log
```

**Note:**

  * Do **not** activate a host virtual environment inside this script.
  * All code runs inside the container.

-----

### 8\. Key Points to Remember

  * Your host virtual environment is **ignored** inside the container.
  * All Python commands must run via `apptainer exec`.
  * The NVIDIA container already includes a **GPU-compatible PyTorch build**.
  * Your project directory is automatically **visible** inside the container.

-----

If you want, we can extend this README with:

  * A section on persistent environments
  * Best practices for HPC workflows with Apptainer
  * A build command to create your own customized container

Would you like me to elaborate on one of those additional sections, or do you have any other questions about using Apptainer?