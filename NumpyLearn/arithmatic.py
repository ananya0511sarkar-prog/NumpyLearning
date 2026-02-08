import numpy as np

array=np.array([1,2,3])

#part1: Scaler Arithmatic:
print(array+1)
print(array*2)
print(array/2)
print(array**2)

#part2: Vector Arithmatic:
print(np.sqrt(array))
print(np.round(array))
print(np.ceil(array))
print(np.floor(array))

print(np.pi)

#exercise: calculate Area: pi*r^2
radii = np.array([1,2,3])
ans=(np.pi)*(radii**2)
print(ans)

#part3: Element wise Arithmetic:
array1=np.array([1,2,3])
array2=np.array([4,5,6])

print(array1 + array2)
print(array1 * array2)
print(array1 / array2)
print(array1 ** array2)

#part4: Comparison  Operator:(it kinda filters out)
scores = np.array([91, 55 , 100 , 73, 82, 64])
print(scores == 100)#Boolean Array

scores[scores<60]=0#assignig 0 where the score is lesser than 60
print(scores)




