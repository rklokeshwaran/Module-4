# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program
Add Code here
'''
dict1={
    1:"Iron man",
    2:"Captain America",
    3:"Thor",
    4:"Winter Solider",
    5:"Spider man",
    6:"Hulk",
    7:"Hawk eye"
}
print(sorted(dict1.items()))
print(sorted(dict1.items(),key=lambda item: item[1]))
'''
## Sample Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-4> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-4\sorted dicionary.py'
[(1, 'Iron man'), (2, 'Captain America'), (3, 'Thor'), (4, 'Winter Solider'), (5, 'Spider man'), (6, 'Hulk'), (7, 'Hawk eye')]
[(2, 'Captain America'), (7, 'Hawk eye'), (6, 'Hulk'), (1, 'Iron man'), (5, 'Spider man'), (3, 'Thor'), (4, 'Winter Solider')]
'''
<img width="936" height="141" alt="image" src="https://github.com/user-attachments/assets/f8362e6c-a2aa-46f8-8e6f-a88067492ae4" />

## Result

