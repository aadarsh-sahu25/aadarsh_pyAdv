import numpy as np
a1=np.array([[1,2,3],[4,5,6],[7,8,9]])
'''
print(round(a1.mean(),2),round(a1.var(),3),sep='\n')
#print(f"mean: {a1.mean():.2f}\nvariance: {a1.var():.2f}")

'''
'''
print(a1.diagonal(),a1.trace(),sep='\n')
print(a1.transpose())

'''
#print(a1.max(),a1.min(),sep='\n')
'''
print(sum(a1))  # list of column-wise sum 
b=np.array([10,2j,3])
print(sum(b))
'''
"""
print(a1.sum())  #sum of all elements of the array, here 45
print(a1.prod()) #product of all elements of the array

print(a1%2)
[[1 0 1]
 [0 1 0]
 [1 0 1]]
"""
# peak to peak method of numpy
#print(np.ptp(a1))

    # reshape
'''
print(a1.shape)
a2=a1.reshape((1,9,1))  # reshaping must be in a valid form
print(a2)
'''
# flatten and ravel
a3=a1.flatten()
a4=a1.ravel()
#print(a3,a4,sep='\n')
"""
flatten create a copy does not affect the original a1 array.While ravel create a view of the a1 array 
so any changes to a4 will lead to corrs. change to a1.

"""
'''
a3[1]=22
print(a1,a3,sep='\n')
# no change in a1
a4[1]=22
print(a1,a3,sep='\n')
# a1 also changed

#   copy and view: copy have its own data(owns the data) while view does not own the data

b=np.array([1,2,3,4])
c=b.copy()
d=b.view()
# base in an attribute not a method
print(c.base)     # None ,  meaning it has its own data no base
print(d.base)     # [1,2,3,4]
'''

""" 
sort
a=np.array([[3,45,2],[56,3,-7],[8,6,5]])
'''
a.sort() 
row wise sorting
[[ 2  3 45]
 [-7  3 56]
 [ 5  6  8]]
'''
a.sort(axis=0)  # column wise sorting
print(a)

[[ 3  3 -7]
 [ 8  6  2]
 [56 45  5]]

"""
# resize
arr=np.array([[1,2,3],[4,5,6]])
arr.resize((3,3))
print(arr)
