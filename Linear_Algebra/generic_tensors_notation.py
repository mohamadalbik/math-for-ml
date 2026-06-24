'''
this file is for studying high dimensional tensors
and we will have a rank 4 tensor example about a training batch
for images in ML
'''
import torch
#first dimension is for number of images in the training batch
#second dimension is for the images height in pixels,e.g.: 28 MNIST digits
#third dimension is for the images width in pixels,e.g.: 28
#and the fourth dimension is for the number of color channels (RGB)
images_pt = torch.zeros([2, 28, 28, 3])#[objects, columns, rows, layers]
print(images_pt.shape)
print(images_pt)

#End_of_file
