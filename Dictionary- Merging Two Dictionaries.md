## Dictionary Operations in Python: Merging Two Dictionaries

## 🎯 Aim
To write a Python program that merges **two dictionaries** and combines their key-value pairs.

## 🧠 Algorithm
1. Define two dictionaries `dict1` and `dict2` with some key-value pairs.
2. Define a function `merge()` that merges the two dictionaries using the `**` unpacking operator.
   - The merged result will combine keys from both dictionaries. If a key exists in both, the value from `dict2` will overwrite that from `dict1`.
3. Call the `merge()` function and print the merged dictionary.

## 🧾 Program

Add code here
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
dict2={
    8:"Batman",
    9:"Super man",
    10:"Cyborg",
    11:"Nightwing",
    12:"Red hood",
    13:"Flash",
    14:"Aqua man"
}
def merge(d1,d2):
    d={**d1,**d2}
    print(d)
merge(dict1,dict2)
'''
## Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-4> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-4\merge_dictionary.py'
{1: 'Iron man', 2: 'Captain America', 3: 'Thor', 4: 'Winter Solider', 5: 'Spider man', 6: 'Hulk', 7: 'Hawk eye', 8: 'Batman', 9: 'Super man', 10: 'Cyborg', 11: 'Nightwing', 12: 'Red hood', 13: 'Flash', 14: 'Aqua man'}
'''
<img width="925" height="110" alt="image" src="https://github.com/user-attachments/assets/1795d215-4bb0-48c2-bd18-f3c320ccc190" />

## Result
