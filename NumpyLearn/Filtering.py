import numpy as np
#Filtering: refers to the process of removing or 
# modifying certain data points from a dataset based on 
# specific criteria. This technique is commonly used in 
# data analysis, machine learning, and signal processing 
# to improve the quality of the data and enhance the 
# performance of algorithms. Filtering can be applied to 
# various types of data, 
# including numerical, categorical, and time-series data.

#In easy words it's a process of selecting element or an array
# that mathces a given condition

#2D Array
ages=np.array([[18,19,49,56,78,55,100,6,2,67,90,48]])
teenagers=ages[(ages>=13) & (ages<19)]
print(teenagers)#the output will be 1D array
#but the pro is, my original array is not changed.

even_ages=ages[ages%2==0]
print(even_ages)

odd_ages=ages[ages%2!=0]
print(odd_ages)

#now if I wanna keep the shape or dimwnsion same as 
# original array:

#variable=np.where(condition, original_array, -1/0/other value)
filtered_ages=np.where((ages>=13) & (ages<19), ages, -1)
print(filtered_ages)