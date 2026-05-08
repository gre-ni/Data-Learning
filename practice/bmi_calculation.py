import numpy as np 

weight = [56, 78, 99, 98, 65]
height = [1.40, 1.70, 1.67, 1.79, 1.65]

np_weight = np.array(weight)
np_height = np.array(height)

bmi = np_weight / np_height ** 2

print(bmi)
print(bmi > 26)
print(bmi[bmi > 26])