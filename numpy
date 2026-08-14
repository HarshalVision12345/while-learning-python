# import numpy as np 
# n1 = np.array([1,2,3,4,5,6])
# print(n1)
# print(type(n1))

# n2 = np.array([[4,3,6,7],[1,2,3,4]])
# print(n2)

# INITIALIZING NUMPY ARRAY WITH ZEROS 
# import numpy as np 
# n1 = np.zeros((1,2))
# print(n1)
# n2 = np.zeros((3,6))
# print(n2)

# INITIALIZING A NUMPY ARRAY WITH SAME NUMBER -----------------
# import numpy as np  
# n1 = np.full((2,2),5)
# print(n1)


# INITIALIZING A NUMPY ARRAY WITIN A RANGE ------------------
# np.arange---------------------->
# import numpy as np 
# n1 = np.arange(1,100)
# print(n1)

# n2 = np.arange(1,101,3)
# print(n2)

# INITIALIZING A NUMPY ARRAY WITH RANDOM NUMBERS--------------
# import numpy as np 
# n1 = np.random.randint(1,100,5)
# # n1 = np.random.randint(1,100,1)
# print(n1)

# CHECKING THE SHAPE OF NUMPY ARRAY --------------------------
# import numpy as np 
# n1 = np.array([[4,3,6,7],[1,2,3,4]])
# print(n1.shape)
# n1.shape = (4,2)
# print(n1.shape)   

# JOINGINING NUMPY ARRAY ----------------------------------->
# import numpy as np 
# n1 = np.array([1,2,3,4])
# n2 = np.array([5,6,7,8])
# print(np.vstack((n1,n2)))
# print(np.vstack((n2,n1)))

# print(np.hstack((n1,n2)))
# print(np.hstack((n2,n1)))   

# print(np.column_stack((n1,n2)))

# NUMPY INTERSECTION AND DIFFERENCE ----------------------------------------->
# intersect1d--------
# import numpy as np 
# n1 = np.array([1,2,3,5,4])
# n2 =np.array([4,5,6,7,8]) 
# print(np.intersect1d(n1,n2)) # GIVE COMMON ELEMENTS FROM BOTH THE ARRAY 

# print(np.setdiff1d(n1,n2)) #GIVE UNIQUE ELEMENT FROM THE ARRAY (N1)

# print(np.setdiff1d(n2,n1)) #GIVE UNIQUE ELEMENT FROM THE ARRAY (N2)


# ADDITION OF NUMPY ARRAY ------------------------------------------------------>
# import numpy as np 
# n1 = np.array([10,20])
# n2 = np.array([30,40])
# print(np.sum([n1,n2]))  #GIVE SUMATION OF ALL ELEMENTS OF BOTH ARRAYS 
# print(np.sum([n1,n2],axis=0)) #GIVE SUMATION OF ALONG COLOUM 
# print(np.sum([n1,n2],axis=1)) #GIVE SUMATION OF ALONG ROW

# basic addition ==========================>
# import numpy as np 
# n1 = np.array([10,20,30])
# n1 = n1+1
# print(n1)

# basic subtrctoin ==========================>
# n1 = n1-1
# print(n1)

# basic multiplication ========================>
# n1 = n1*2
# print(n1)

# basic division ==============================>
# n1 = n1/2
# print(n1)

# FINDING MEAN --------------------------------------->
# import numpy as np 
# n1 = np.array([10,20,30,40,50])
# print(np.mean(n1))

#   FINDING STANDARD DEVIATION ------------------------>
# print(np.std(n1))

# FINDING MEDIAN --------------------------------------->
# print(np.median(n1))


# NUMPY MATRIX ------------------------------------------->
# import numpy as np 
# n1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(n1)       
# print(n1[0])
# print(n1[:,1])

# print(n1[:,2])

# MATRIX TRANPOSING ------------------------------>
# print(np.transpose(n1))

# NUMPY MATRIX MULTIPLICATION -------------------------------->
# import numpy as np 
# n1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
# n2 = np.array([[9,8,7],[6,5,4],[3,2,1]])

# print(n1.dot(n2))

# print(n2.dot(n1))

# NUMPY SAVE AND LOAD --------------------------------------------------->
# import numpy as np 
# n1 = np.array([10,20,30,40,50])
# np.save('my_numpy',n1)

# n2 = np.load('my_numpy.npy')
# print(n2)

# CREATING IDENTITY MATRIX ---------------------------------
# import numpy as np 
# # eye(size)
# identity_matrix = np.eye(3)
# print(identity_matrix)

# # CHECKING DIMENSION -----------------------------
# import numpy as np 
# arr_1d = np.array([1,2,3])
# arr_2d = np.array([[1,2,3],[4,5,6]])
# arr_3d = np.array([[1,2],[3,4],[5,6],[7,8]])

# # name.ndim--------------
# print(arr_1d.ndim)
# print(arr_2d.ndim)
# print(arr_3d.ndim)

# # CHECKING DATA TYPE OF ELEMENT -----------------------------
# import numpy as np 
# arr = np.array([10,20,45.67,32.0])
# print(arr.dtype)

# CHANGING THE DATA TYPE  -----------------------------
# import numpy as np 
# arr = np.array([2.5,4.0,4.5,1.9,3.4])
# int_arr = arr.astype(int)
# print(int_arr)
# print(int_arr.dtype)

# INDEXING  ARRAY -----------------------------------------------------
# import numpy as np 
# arr = np.array([10,20,30,40,50])

# print(arr[0])
# print(arr[3])
# print(arr[-1])

# SLICIING ARRAY -----------------------------------------------------------------
# import numpy as np 
# arr = np.array([10,20,30,40,50,60])
# print(arr[0:5])
# print(arr[:3])
# print(arr[::2])
# print(arr[::-1])

# FANCY INDEXING ------------------------------------------------------------------------
# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70])

# print(arr[[0,2,4,5]])

# BOOLEAN MASKING --------------------------------------------------------------------
# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70,80])

# print(arr[arr>24]) 

# RESHAPING AND MANIPULATING ARRAY ------------------------------------------------------------
# import numpy as np 
# arr = np.array([1,2,3,4,5,6])
# reshape_Arr = arr.reshape(2,3)
# print(reshape_Arr)

# flatten ----------------------------------------------->copy
# ravel-------------------------------------------------->view  
# import numpy as np 
# arr_2d = np.array([[1,2,3],[4,5,6]])
# print(arr_2d.ravel())
# print(arr_2d.flatten())

# ADVANCE NUMPY ---------------------------------------------------------------------------
# import numpy as np 
# arr = np.array([10,20,30,40,50])
# print(arr)
# new_arr = np.insert(arr,3,90)
# print(new_arr)

# INSERT IN 2D ARRAY --------------------------------------------------------
# import numpy as np 
# arr_2d = np.array([[1,2],[4,5]])
# print(arr_2d)
# new_arr_2d = np.insert(arr_2d,1,[6,5],axis= 0)
# print(new_arr_2d)

# APPEND IN ARRAY ------------------------------------------------------------
# import numpy as np 
# arr = np.array([10,20,30])
# print(arr)
# new_arr = np.append(arr,[40,50,60])
# print(new_arr)

# CONCATENATION -----------------------------------------------------------------------
# np.concatenate(array1,array2,axis=0)
# axis = 0 -----> vertical stacking 
# axis = 1 -----> horizontal stacking 

# import numpy as np 
# arr1 = np.array([1,2,3])
# arr2 = np.array([4,5,6])
# new_arr = np.concatenate((arr1,arr2))
# new_arr = np.concatenate((arr1, arr2),axis=0)
# print(new_arr)

# DELETE -----------------------------------------------------------------------------
# np.delete(array,index,axis)
# flattern array 

# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70,80])
# new_arr = np.delete(arr,0)
# print(new_arr)

# DELETING 2D ARRAY------------------------------------------------------------------------
# import numpy as np 
# arr_2d = np.array([[1,2,3],[4,5,6]])
# # new_arr = np.delete(arr_2d,0,axis=0)
# new_arr = np.delete(arr_2d,0,axis=1)
# print(new_arr)

# STACKING ------------------------------------------
# VERTICALLY -----> vstack() row wise 
# HORIZONTAL -----> hstack() row wise 

import numpy as np 
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
print(np.vstack((arr1,arr2)))
print(np.hstack((arr1,arr2)))

# SPLITTING ------------------------------------------
# """
# np.split()
# equal

# np.hsplit()
# np.vsplit()
# """

import numpy as np 
arr = np.array([10,20,30,40,50,60])
print()
print(np.split(arr,3))

# BROAD CASTING ------------------------------------------------
# import numpy as np 
# prices = np.array([100,200,300])
# discount = 10 

# final_prices = []

# for price in prices :
#     final_price = price - (price*discount/100)
#     final_prices.append(final_price)

# print(final_prices)

# -------------------------------------------------------------
# import numpy as np 
# matrix = np.array([[1,2,3],[4,5,6]])
# vector = np.array([10,20,30])

# result = matrix + vector
# print(result)

# -------------------------------------------------------------(ERROR AYEGA JI)
# import numpy as np 
# arr1 = np.array([[1,2,3],[4,5,6]])
# arr2 = np.array([1,2]) # DONO KA DIMENSION SAME NHI HAI 
# result = arr1+arr2
# print(result)

# HANDILING MISSING VALUES -------------------------------------------------------
# np.isnan(array)

# import numpy as np 
# arr = np.array([1,2,np.nan,4,np.nan,6])

# print(np.isnan(arr))

# np.nan_to_num() , default number --> 0------------------------------------------------
# import numpy as np 
# arr = np.array([1,2,np.nan,4,np.nan,6])
# # new_arr = np.nan_to_num(arr)
# # print(new_arr)

# new_arr = np.nan_to_num(arr,nan=90)
# print(new_arr)

# np.isinf(array) -->10*10000--------------------------------------------------------------------
# import numpy as np 
# arr =  np.array([1,2,np.inf,4,5,-np.inf])
# print(np.isinf(arr))
