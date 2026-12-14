# Classes and Objects in Python: Calculate the Area of a Circle

## 🎯 Aim
To write a Python program that calculates the **area of a circle** based on the radius provided by the user. This program uses a class named `cse` and a method `mech` to perform the calculation.

## 🧠 Algorithm
1. **Get user input**: Take the radius of the circle as input from the user.
2. **Define the class**: Create a class named `cse`.
3. **Define the method**: Inside the class, define the method `mech` to calculate the area of the circle using the formula:  
   Area = pi *r^2 
4. **Execute the program**: Create an object of the class and call the method with the radius value.

## 🧾 Program

Add code here
'''
import math
class cse:
    def __init__(self,r):
        self.r=r
    def mech(self):
        return math.pi*self.r**2
a=float(input())
c=cse(a)
print(c.mech())
'''
## Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-4> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-4\circle.py'
10
314.1592653589793
'''
<img width="1083" height="90" alt="image" src="https://github.com/user-attachments/assets/29725370-3691-429c-aab2-a3234ab08dfa" />

## Result
