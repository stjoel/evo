
import os
# Disable FP8 (forces FP16/FP32)
os.environ["TRANSFORMER_ENGINE_DISABLE_FP8"] = "1"

import torch
from evo2 import Evo2

def test_torch_and_cuda():
    print(f"Torch version: {torch.__version__}")
    print("CUDA version:", torch.version.cuda)
    print(f"cudnn version: {torch.backends.cudnn.version()}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA device count: {torch.cuda.device_count()}")
        for i in range(torch.cuda.device_count()):
            print(f"Device {i}: {torch.cuda.get_device_name(i)}")
    else:
        print("No CUDA devices available.")
        
    print(f"Current device: {torch.device('cuda' if torch.cuda.is_available() else 'cpu')}")
    
    print("CUDA available:", torch.cuda.is_available())
    print("CUDA memory allocated (before model):", torch.cuda.memory_allocated())

def test_evo():
    """
    Runs a test inference using the Evo2 model on a sample DNA sequence.
    This function initializes the Evo2 model with the 'evo2_7b' configuration,
    tokenizes a sample DNA sequence ('ACGT'), and performs a forward pass
    to obtain the output logits. The logits and their shape are printed.
    Returns:
        None
    """

    evo2_model = Evo2('evo2_7b')
    evo2_model

    sequence = 'ACGT'
    input_ids = torch.tensor(
        evo2_model.tokenizer.tokenize(sequence),
        dtype=torch.int,
    ).unsqueeze(0).to('cuda:0')

    outputs, _ = evo2_model(input_ids)
    logits = outputs[0]

    print('Logits: ', logits)
    print('Shape (batch, length, vocab): ', logits.shape)

def main():
    print("Hello from evo!")
    test_torch_and_cuda()
    
    test_evo()
    
if __name__ == "__main__":
    main()
