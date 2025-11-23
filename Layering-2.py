#coding a layer
inputs = [1,2,3,2.4]
weights1 = [0.2,0.8,-0.5,2.5] 
weights2 = [0.5,0.7,-0.3,1.5] 
weights3 = [0.3,0.6,-0.2,1.2] 
bias1  =  2.0 
bias2  =  4.0
bias3 =  1.5 

#weights and biases are the tunable parameters which influence the output and thats how a neural network learns or trains
output = [inputs[0]*weights1[0] + inputs[1]*weights1[1] + inputs[2]*weights1[2] + inputs[3]*weights1[3],
          inputs[0]*weights2[0] + inputs[1]*weights2[1] + inputs[2]*weights2[2] + inputs[3]*weights2[3],
          inputs[0]*weights3[0] + inputs[1]*weights3[1] + inputs[2]*weights3[2] + inputs[3]*weights3[3]]
print(output)