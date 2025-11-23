# making neural networks painfully simple and coding a simple neuron without loops 

inputs1 = [2.1,3.4,4.5,7.2]
weights1 = [1.2,2.1,3.7,4.6] # every input will have a unqiue weight 
bias1  =  3.0 # every neuron has a unique bias

inputs2 = [1,2,3]
weights2 = [0.2,0.8,-0.5] 
bias2  =  2.0 

output  = inputs2[0]*weights2[0] + inputs2[1]*weights2[1] + inputs2[2]*weights2[2] + bias2
print(output)
