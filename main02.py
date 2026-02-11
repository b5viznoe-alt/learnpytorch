import torch

#Random numbers

random_image_size_tensor = torch.rand(size=(244, 244, 3))
print(random_image_size_tensor.shape, random_image_size_tensor.ndim)

#Only zeroes and ones (binary)

zeros = torch.zeros(size=(3, 4))
print(zeros)

ones = torch.ones(size=(3, 4))
print(ones)

#Creating a range of tensors like 1 to 10
#torch.arange(start, end, step)

zero_to_ten = torch.arange(start=0, end=10, step=1)
print(zero_to_ten)

#Create a tensor with the same shape as another one

ten_zeros = torch.zeros_like(input=zero_to_ten)
print(ten_zeros)