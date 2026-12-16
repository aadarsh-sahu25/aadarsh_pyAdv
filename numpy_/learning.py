
import numpy as np
#a1=np.array([[1,2,4.5],[-7,8,9],[10,11,6] ],dtype='str')
#print(a1,a1.dtype,sep='\n')
#print(type(a1))

#a2=np.array([ [1,2],[4] ])
'''
error: inhomogenous shape
'''
#a3=np.array([1,4.5,'7'])
#print(a3,a3.dtype,sep='\n')
# dtype=U32

#a=np.array([[3,4j],[0,0.1]])
#print(a,a.dtype,sep='\n')
'''
[[3. +0.j 0. +4.j]
 [0. +0.j 0.1+0.j]]
complex128
'''
# dimension,shape and size
'''
a4=np.array([ [1,2],[3,4],[7,9] ])
print(a4.size)  # total no. of elements:- 6
print(a4.shape) # shape of the array:- (3,2)
print(a4.ndim)  # dimension of the array:- 2
'''
'''
a5=np.array(69)
print(a5.size)  # 1
print(a5.shape) # ()
print(a5.ndim)  # 0
'''
'''
a6=np.array([1,2,3.14])
print(a6.size)  # 4
print(a6.shape) # (3,) **
print(a6.ndim)  # 1
'''
'''
a7=np.array([ [ [1,2,5],[3,4,-8] ],[ [54,67,0],[7,9,8] ] ],dtype='str')
print(a7.size)  # 12
print(a7.shape) # (2,2,3)
print(a7.ndim)  # 3
'''

# other creation of numpy arrays
'''
a1=np.zeros((2,2))
print(a1)
a1=np.ones((3,3),dtype='i4')    # default dtype= float64
print(a1)
'''
'''
a2=np.full((3,3),7,dtype='int')
print(a2)
a3=np.identity(3,dtype='int')
print(a3)
'''
        # arange and reshape
'''
a4=np.arange(12,0,-1)
print(a4)      # [12 11 10  9  8  7  6  5  4  3  2  1]
a4=a4.reshape(3,4)  # make sure of total no. of elements equal to the no. of elements in the original array
print(a4)

print(a4.reshape(2,2,3))    # an array of 2 elements,each of which of 2 elements,each of which is of 3 elements

"""
[[[12 11 10]
  [ 9  8  7]]

 [[ 6  5  4]
  [ 3  2  1]]]
"""
'''
        # linspace
'''
print(np.array(np.linspace(1,10,4),dtype='i4'))
    # [ 1  4  7 10]

print(np.array(np.linspace(1,10,7)))
    # [ 1.   2.5  4.   5.5  7.   8.5 10. ]
'''

#indexing and slicing
'''
a1=np.array([[1,2,3],[9,80,76]])
print(a1[-1,2],a1[1][-1])           # 76 76

a2=np.array([ [ [1,2,3],[9,8,-7],[77,23,0.01] ],[ ['81',5,6],[11,22,33],[44,55,66] ] ])
print(a2,a2.dtype,sep='\n')
""" [['81' '5' '6']
  ['11' '22' '33']
  ['44' '55' '66']]] 
<U32
  """
print(a2[-1,-3,0],a2[0][-2][1])     # 81 8
'''
    #slicing
#a2=np.array([ [ [1,2,3],[9,8,-7],[77,23,0.01] ],[ [81,5,6],[11,22,33],[44,55,66] ] ],dtype='int')
#print(a2[1:,-1::-2,2])      # [[66  6]]
