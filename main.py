import torch

def main():
    
    # verify that torch and cuda are available
    print("Hello from evo!")
    print(f"Torch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA device count: {torch.cuda.device_count()}")
        for i in range(torch.cuda.device_count()):
            print(f"Device {i}: {torch.cuda.get_device_name(i)}")
    else:
        print("No CUDA devices available.")
    print(f"Current device: {torch.device('cuda' if torch.cuda.is_available() else 'cpu')}")

    
    
if __name__ == "__main__":
    main()
