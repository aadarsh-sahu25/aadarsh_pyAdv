import numpy as np
a1=np.array([[1,2,3],[4,5,6],[7,8,9]])
a2=np.array([[1,1,1],[2,2,2],[1,2,3]])

# operations
#print(a1,a2,sep='\n')
#print(a1+a2)    # add corresponding elements of the arrays
#print(a1*a2)    # multiply corresponding elements of the arrays (it is not matrix multiplication)
'''
[[ 1  2  3]
 [ 8 10 12]
 [ 7 16 27]]
'''
#print(a1%3) # returns array of elements % n
'''
[[1 2 0]
 [1 2 0]
 [1 2 0]]
 '''

    # iterating arrays

#1. normal traversing via for loop(s).
'''
for x in a1:
    for y in x:
        print(y,end=' ')
'''
#2. iterating using  "nditer"
'''
for e in np.nditer(a1):
    print(e,end=' ')
print()
'''

"""
    nditer is very useful with very high dimensionality of array
"""
'''
a=np.array([[[11,22],[23,34]],[[45,56],[67,78]]])
for e in np.nditer(a):
    print(e,end=' ')
'''
    # nd-enumerate

'''
a=np.array([[[11,22],[23,34]],[[45,56],[67,78]]])
for id,e in np.ndenumerate(a):
    print(id,e,sep=': ')
'''
"""
(0, 0, 0): 11
(0, 0, 1): 22
(0, 1, 0): 23
(0, 1, 1): 34
(1, 0, 0): 45
(1, 0, 1): 56
(1, 1, 0): 67
(1, 1, 1): 78
"""
    #join
a1=np.array([10,20,30])
a2=np.array([5,10,20])
#print(np.concatenate([a1,a2]))
#print(np.concatenate((a1,a2)))
a3=np.array([[1,2],[3,4]])
#print(np.concatenate((a1,a3[1])))

a4=np.array([[10,20],[30,40]])
#print(np.concatenate((a3,a4)))
'''
[[ 1  2]
 [ 3  4]
 [10 20]
 [30 40]]
 '''
#print(np.concatenate((a3,a4),axis=1))
'''
[[ 1  2 10 20]
 [ 3  4 30 40]]
'''
# stacking
"""
stacking is same as concatenate ,the only difference is that stacking is done along a new axis. (increase the dimension by 1)
"""
a=np.array([10,20,30])
b=np.array([1,2,3])
#print(np.stack([a,b]))
"""
[[10 20 30]
 [ 1  2  3]]
 """
c=(np.stack((a,b),axis=1))   # column wise stacking
#print(c,c.ndim,c.shape,sep='\n')
'''
[[10 20 30]
 [ 1  2  3]]
[[10  1]
 [20  2]
 [30  3]]
2
(3, 2)
'''

    #split
a1=np.array([10,20,30,40,50,60])
#print(np.array_split(a1,5))
#[array([10, 20]), array([30]), array([40]), array([50]), array([60])]

#print(np.split(a1,4))  # ERROR, equal divison possible for split method

    #Search
"""
a1=np.array([1,5,2,3,4,2,4,3,4])
print(np.where(a1==4))
print(np.where(a1%2==1))
#(array([4, 6, 8]),)
#(array([0, 1, 3, 7]),)
#print(np.where(a1==4 and a1%3==0))  
# ERROR: The truth value of an array with more than one element is ambiguous
"""
a=np.array([[34,5,1],[8,4,3],[7,-7,6]])
#print(np.where(a%2==0))
# (array([0, 1, 1, 2, 2]), array([2, 0, 1, 1, 2]))  ist array representing row index and 2nd represents column index

    #sorting
b=np.sort(a)
#print(b)   # row wise sorting
'''
[[1 5 6]
 [3 4 8]
 [6 7 8]]
'''
c=np.sort(a,axis=0) # column wise sorting
#print(c)

    # filter
a1=np.array([10,14,26,7,-87])
lis=[True,False,True,True,False]
a2=a1[lis]
#print(a2)
#[10 26  7]
a3=a1[a1>10]
#print(a3)
#[14 26]
a=np.array([[1,5,6],[8,4,3],[7,8,6]])
print(a[a%2])   # using index array 
'''
[ [1,1,0]
  [0 0 1]
  [1 0 0] ]
'''

"""
Output:
[[[8 4 3]
  [8 4 3]
  [1 5 6]]

 [[1 5 6]
  [1 5 6]
  [8 4 3]]

 [[8 4 3]
  [1 5 6]
  [1 5 6]]]
  """
