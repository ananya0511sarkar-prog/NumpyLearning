import numpy as np
#we need 2D Array 
array=np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9,10,11,12],
                [13,14,15,16]])

#1st row
#print(array[0])

#last row
#print(array[-1])

#array[start:end(n-1):step or jump]
#print(array[1:4])
#print(array[1:4:2])

#empty means actual start , end 
#print(array[::2])

#important case
#print(array[::-1])
#print(array[::-2])


# this was for row selection now we'll learn col selection:
#1st col:
#print(array[:,0])

#last col
#print(array[:,-1])

#print(array[:,0:3])

#print(array[:,::2])

#reverse col
#print(array[:,::-1])

#another important part: array[row,col] and start:end=n-1
#print(array[0:2, 0:2])
#print(array[:2, :2])
print(array[1:3, 2:])

