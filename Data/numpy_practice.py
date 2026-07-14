import numpy as np 

age_of_employees = np.random.randint(18,55,20)
print(age_of_employees)
print(f'The mean age of employees is: {np.mean(age_of_employees)}')
print(f'The maximum age of employees is: {np.max(age_of_employees)}')
print(f'The minimum age of employees is: {np.min(age_of_employees)}')
age_below_20 = len(age_of_employees[age_of_employees<20])
age_above_50 = len(age_of_employees[age_of_employees>50])
print(f'The number of employees below age 20 years old are: {age_below_20}')
print(f'The number of employees above age 50 years old are: {age_above_50}')
