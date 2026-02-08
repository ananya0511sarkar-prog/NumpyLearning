import numpy as np
#It summersizes the data and typically returns a single value.
array1=np.array([[1, 2, 3, 4, 5],
                [6,7,8,9,10]])

print(np.sum(array1))
print(np.mean(array1))
print(np.std(array1))#standard deviation
print(np.var(array1))#variance
print(np.min(array1))
print(np.max(array1))

#the position or the index of min & max value
print(np.argmin(array1))#arg means argument
print(np.argmax(array1))

#sum of all col or row:
print(np.sum(array1, axis=0))  # sum along columns
print(np.sum(array1, axis=1))  # sum along rows