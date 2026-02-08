import numpy as np
#Broadcasting allows Numpy to perform operations on arrays with different shapes. It is a powerful mechanism 
# that enables element-wise operations on arrays 
# of different sizes and dimensions without 
# the need for explicit loops.

#the sufficient condition is,
#1. dimensions have the same size (row, col)
#or
#2.one of the dimension has the size of 1

#2D array
array1=np.array([[1,2,3,4]])
array2=np.array([[1],[2],[3],[4]])
print(array1.shape)
print(array2.shape)
print(array1*array2)

array3=np.array([[1,2,3,4],
                 [5,6,7,8]])
array4=np.array([[1],[2],[3],[4]])
print(array3.shape)
print(array4.shape)
#print(array3*array4)#this will give an error

array5=np.array([[1,2,3,4],
                 [5,6,7,8],
                 [9,10,11,12],
                 [13,14,15,16]])
array6=np.array([[1],[2],[3],[4]])
print(array5.shape)
print(array6.shape)
print(array5*array6)

#Exercise
array6=np.array([[1,2,3,4,5,6,7,8,9,10]])
array7=np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
print(array6.shape)
print(array7.shape)
#print(array6*array7)
print(array7*array6)