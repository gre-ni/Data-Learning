import numpy as np 

weight = [56, 78, 99, 62, 65]
height = [140, 170, 167, 183, 165]

np_weight = np.array(weight)
np_height = np.array(height)

bmi = np_weight / np_height ** 2