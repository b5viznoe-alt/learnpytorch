import torch

mainTensor = torch.rand(size=(10, 10))

print(f"The tensor's dimension is {mainTensor.ndim}")
print(f"The tensor's datatype is {mainTensor.dtype}")
print(f"The tensor's shape is {mainTensor.shape}")
print(f"Device tensor is stored on {mainTensor.device}")