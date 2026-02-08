import numpy as np
array=np.array(['A'])
print(array.ndim)#prints dimension of array

array=np.array([['A','B','C'],
                ['D','E','F'],
                ['G','H','I']])

print(array.ndim)

array=np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                [['J','K','L'],['M','N','O'],['P','Q','R']],
                [['S','T','U'],['V','W','X'],['Y','Z','*']]])
print(array.ndim)

print(array.shape)#will give me tuple => (3(depth),3(row),3(col))
#for python list we do "chain indexing" like:
#print(array[0][0][0])
#here we'll use "Multi dimensional Indexing"
print(array[0,0,0])

#Exercise print your name using multi dimensional indexing
Name=array[1,2,2]+array[0,2,2]+array[1,1,0]
print(Name)

