# We have to import numpy as np since we are working on calculations.
import numpy as np
x=np.array ([[25,2],[5,26],[3,7]])
print(x)

# when we are shaping the matrix we use np.shape. 
x=np.array ([[25,2],[5,26],[3,7]])
m=np.shape(x)
print(m)

# when we are transposing we use np.transpose
x=np.array ([[25,2],[5,26],[3,7]])
t=np.transpose(x)
print(t)

    #    C
A=([[3,4],[5,6],[7,8]])
n=np.array([[3,4],[5,6],[7,8]])
print(n)
# result=x@n
# print("x @ n result")

# we have to first import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
# we have to use a lambda value which is 5 since it has no name
lambda_value=5
# we generate the samples
samples=np.random.poisson(lam=lambda_value,size=1000)

# we now calculate the sample mean
sample_mean=np.mean(samples)
print("sample Mean:",sample_mean)

# we now plot the histogram
plt.figure()
plt.hist(samples,bins=range(min(samples),max(samples)+2),color="red",alpha=0.7)
plt.title("HISTIGRAM SHOWING 1000 POISSON SAMPLES OVER NUMBER OF CUSTOMERS 5")
plt.xlabel("Number of customers per day")
plt.ylabel("Frequency")
plt.show()
# we use plt.show to view our histogram 





