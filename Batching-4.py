import numpy as np

#trying to make input as batches 
inputs = [[1,2,3,2.4],[2,3,4,5],[3,4,5,6]] #size (3,4)

weights = [[0.2,0.8,-0.5,2.5] ,[0.5,0.7,-0.3,1.5] ,[0.3,1.2,-0.5,1.2] ] #size (3,4) so it needs to get transposed 
biases = [2.0,4.0,1.5]

weights2 = [[0.2,0.7,0.13],[1.2,0.75,0.367],[0.32,0.45,0.99]] 
biases2 = [1.0,2.0,3.0]

layer1_output = np.dot(inputs,np.array(weights).T) + biases   
print(layer1_output)
layer2_output = np.dot(layer1_output,np.array(weights2).T) + biases2
print(layer2_output)