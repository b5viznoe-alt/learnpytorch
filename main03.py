import time
start_time = time.time()

#Defaul datatypes for tensors is float32
import torch

#float32 tensor
float_32_tensor = torch.tensor([3.0, 6.0, 9.0],
                               dtype=None, # defaults to None, which is torch.float32 or whatever datatype is passed
                               device=None, # defaults to None, which uses the default tensor type
                               requires_grad=False# if True, operations performed on the tensor are recorded
                              )

print(float_32_tensor.shape, float_32_tensor.dtype, float_32_tensor.device)

#float16 tensor
float_16_tensor = torch.tensor([3.0, 6.0, 9.0],
                               dtype=torch.float16, # defaults to None, which is torch.float32 or whatever datatype is passed
                               device=None, # defaults to None, which uses the default tensor type
                               requires_grad=False# if True, operations performed on the tensor are recorded
                              )

print(float_16_tensor.shape, float_16_tensor.dtype, float_16_tensor.device)

print("--- %s seconds ---" % (time.time() - start_time))