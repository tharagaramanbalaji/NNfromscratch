import numpy as np

np.random.seed(0)

#trying to make input as batches 
inputs = [[1,2,3,2.4],[2,3,4,5],[3,4,5,6]] #size (3,4)

#using classes and objects for the layers
class layer_dense: 
    def __init__(self,n_inputs,n_neurons):
        self.weights = 0.10 * np.random.randn(n_inputs,n_neurons)
        self.biases = np.zeros((1,n_neurons))   
    def forward(self,inputs):
        self.output = np.dot(inputs,self.weights) + self.biases

layer1 = layer_dense(4,5)
layer2 = layer_dense(5,2)
layer1.forward(inputs)
print(layer1.output)

layer2.forward(layer1.output)
print(layer2.output)