#hardcoding softmax 

import math
layer_outputs = [4.8, 1.21, 2.385]
E = math.e 

exp_values = []

for out in layer_outputs:
    exp_values.append(E**out)

print('exponentiated values:')
print(exp_values)

normbase =  sum(exp_values)
norm_values = []

for value in exp_values:
    norm_values.append(value/normbase)

print(norm_values)

print(sum(norm_values)) # should be 1