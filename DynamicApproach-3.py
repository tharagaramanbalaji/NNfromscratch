#coding a layer with a more dynamic approach
import numpy as np
inputs = [1,2,3,2.4]
weights = [[0.2,0.8,-0.5,2.5] ,[0.5,0.7,-0.3,1.5] ,[0.3,1.2,-0.5,1.2] ]
biases = [2.0,4.0,1.5]

#weights and biases are the tunable parameters which influence the output and thats how a neural network learns or trains
"""
layer_output = []
for neural_weight , neural_bias in zip(weights,biases):
    neuron_output = 0
    for neural_input , weight in zip(inputs,neural_weight):
        neuron_output += neural_input * weight
        neuron_output += neural_bias
    layer_output.append(neuron_output)

print(layer_output)
"""
output = np.dot(weights,inputs) + biases   
print(output)
