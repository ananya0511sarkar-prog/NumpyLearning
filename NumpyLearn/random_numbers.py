import numpy as np
#Random numbers: refers to the generation of numbers that 
# are not predictable and do not follow any specific pattern. 
# Random numbers are widely used in various fields, including 
# statistics, computer science, cryptography, and simulations. 
# They are essential for tasks such as random 
# sampling, random selection, and randomization in experiments.




#this is the new way to generate random integer numbers
rng=np.random.default_rng()
#print(rng.integers())#it's wrong because we have to 
# give the range of numbers we want to generate
print(rng.integers(1,11))#start,end(n-1)
#or
print(rng.integers(low=1,high=11))

#it will give us a random number between 0 and 1
print(rng.random())


#if we want to genersate a rondom numbers in a shape or array:
print(rng.integers(1,11,size=(3,4)))#3 rows and 4 columns=2D array

#if we use seed, we will get the same random numbers 
# every time "we run" the code:
rng=np.random.default_rng(seed=4)#seed is a number that 
#initializes the random number generator.It can be 
# any number but if we change the seed we will get different 
# random numbers.
print(rng.integers(1,11))
print(rng.integers(1,11,size=(3,4)))


#for floating random numbers:
print(np.random.uniform())
print(np.random.uniform(low=1,high=11,size=(3,4)))
#for seed:
rng1=np.random.default_rng(seed=1)
print(rng1.uniform(low=1,high=11,size=(3,4)))

#shuffling an array:
rng2=np.random.default_rng()
arr=np.array([1,2,3,4,5])
rng2.shuffle(arr)
print(arr)

#select 1 element randomly from the array:
rng3=np.random.default_rng()
fruits=np.array(['apple','banana','orange','grape'])
fruit=rng3.choice(fruits)
print(fruit)