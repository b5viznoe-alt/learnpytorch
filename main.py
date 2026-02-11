import torch
print(torch.__version__)



#Scalar

scalar = torch.tensor(7)
print(scalar)

#See tensor's dimension count
print(scalar.ndim)

#Convert tensor into an integer (only works with  one-element tensors)
print(scalar.item())



#Vector
#A single dimension, but can contain many numbers

#The number of [bedrooms, bathrooms] in the house
vector = torch.tensor([3, 2])
print(vector)

#Get vector's dimension count
print(vector.ndim)
#It contains 2 numbers, but has only one dimension
#To count how many dimension a tensor has, we have to count how many "[]" it has on the outside (only one side)

#Get the shape of the vector
print(vector.shape)
#Gives you 2, because it is 2 wide on it's only axis



#MATRIX
MATRIX = torch.tensor([[7, 8],
            [9, 10]])

print(MATRIX)

print(MATRIX.ndim)

print(MATRIX.shape)


#MATRIX AND TENSOR ARE WRITTEN IN CAPITAL, OFTEN DENOTED WITH X OR Y, AND scalar AND vector ARE OFTEN DENOTED WITH AN x OR y


#TENSOR

TENSOR = torch.tensor([[[1, 2, 3],
                        [3, 6, 9],
                        [2, 4, 5]]])

print(TENSOR)

print(TENSOR.ndim)

print(TENSOR.shape )

input()