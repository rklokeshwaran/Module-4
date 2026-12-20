# Exception Handling in Python: Avoiding Index Errors

## 🎯 Aim
To write a Python program that handles an **IndexError** when trying to access an element beyond the available range of a list.

## 🧠 Algorithm
1. Define a list `list1` with some integer elements.
2. Use a **try-except** block:
   - In the `try` block, attempt to access an index that is out of range (e.g., `list1[5]`).
   - In the `except` block, catch the error and print a custom message `"You're out of list range"`.
3. Print the result based on whether the index access succeeds or fails.

## 🧾 Program
Add code here
'''
list1=[1,2,3,4]
try: 
    print(list1[5])
except:
    print("you're out of index")
'''
## Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-4> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-4\list.py'
you're out of index
'''
<img width="916" height="65" alt="image" src="https://github.com/user-attachments/assets/84734979-b9b1-49c3-b173-fb16e6fae7b5" />

## Result
