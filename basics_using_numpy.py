import numpy as np
number1 = np.array([1, 2, 3, 4, 5])
number2 = np.array([[5, 6, 7, 8, 9],[1,2,3,4,5]])
number3  = np.array([[[1, 2, 3]], [[4, 5, 6]], [[7, 8, 9]]])
print(number1)
print(number1.ndim)
print(number2)
print(number2.ndim)
print(number1.shape)
print(number2.shape)
print(number3)
print(number3.ndim)
print(number3.shape)

#Broadcasting
Broadcasting_num1 = np.array([[1, 2, 3], [4, 5, 6]])
Broadcasting_num2 = np.array([[1], [2]])
print(Broadcasting_num1 + Broadcasting_num2)
print(Broadcasting_num1 - Broadcasting_num2) 

#vectorized operations
vectorized_numbers = np.array([1,2,3,4,5])
print(vectorized_numbers +19)
print(vectorized_numbers - 1)
print(vectorized_numbers * 3)
print(vectorized_numbers / 2)
print(vectorized_numbers ** 3)

#Boolean Masking

numerical_values = np.array([[50,98,76,92,11],[43,78,122,17,51]])
print(numerical_values > 50)

#Mean

mean_numbers = np.array([21,54,76,34,90])
print("Mean = ",np.mean(mean_numbers))

#Standard Deviation 

numbers = np.array([7,8,9,22,66])
print("Standard Deviation = ",np.std(numbers))

#sum,min,max

numbers = np.array([65,93,13,54,98,30])
print("sum = ",np.sum(numbers))
print("Min = ",np.min(numbers))
print("Max = ",np.max(numbers))

#Determinant

determinant_numbers = np.identity(3)
print("Determinant = ",np.linalg.det(determinant_numbers))

