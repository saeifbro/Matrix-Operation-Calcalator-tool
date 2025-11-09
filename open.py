

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import random as random

def transpose1(my_array,my_array1):
    print(f"The transpose of the my_array is \n {np.transpose(my_array)}")
    print(f"The transpose of the my_array1 is \n {np.transpose(my_array1)}")


r,c=map(int,input("Enter the rows and columns of the array  :").split())
print(r,c)

n,m=map(int,input("Enter the ranges number of the array  :").split())
print(n,m)


my_array=np.random.randint(n,m,size=(r,c))
print(my_array)




r1,c1=map(int,input("Enter the rows and columns of the array  :").split())
print(r1,c1)

n1,m1=map(int,input("Enter the ranges number of the array  :").split())
print(n1,m1)


my_array1=np.random.randint(n1,m1,size=(r1,c1))
print(my_array1)

try:
    array_join = np.add(my_array, my_array1)
    print(f"the sum of the array is  \n{array_join}")

    array_subtract = np.subtract(my_array, my_array1)
    print(f"the difference of the array is  \n{array_subtract}")

except Exception as e:
    print(f"The arrays must be in the same order for joining and substracting ")

transpose1(my_array, my_array1)

try:

   dot_array=np.dot(my_array,my_array1)
   print(f"the dot product of the array is  \n{dot_array}")


except Exception as e:
    print("Sorry something wrong for the dimension issue.your demension is not match for calculating dot of the arrays ")








try:

    det1 = np.linalg.det(my_array)
    det2 = np.linalg.det(my_array1)

    if det1 != 0:
        inverse_matrix = np.linalg.inv(my_array)
        print(f'The inverse_matrix oft of the array is \n {inverse_matrix}')
    else:
        print(f"It is not a inverse matrix and the array is \n  {my_array}")

    if det2 != 0:
        inverse_matrix1 = np.linalg.inv(my_array1)
        print(f"The inverse_matrix oft of the array is \n {inverse_matrix1}")

    else:
        print(f"It is not a inverse matrix and the array is \n {my_array1}")

except Exception as e:
    print("The matrix must me square matrix for calculating the inverse matrix")









