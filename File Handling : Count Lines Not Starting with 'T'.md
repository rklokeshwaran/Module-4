# File Handling in Python: Count Lines Not Starting with 'T'

## 🎯 Aim
To write a Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'`.

## 🧠 Algorithm
1. Open the file `story.txt` in **read mode**.
2. Initialize a counter `count` to zero.
3. Iterate through each line of the file:
   - Check if the first character of the line is **not** `'T'`.
   - If the line does not start with `'T'`, increment the `count` by 1.
4. After processing all lines, print the `count` value, which represents the number of lines that do not start with `'T'`.

## 🧾 Program
Add code here
'''
with open("story.txt","r") as f:
    s=f.readlines()
    count=0
    for i in s:
        if i[0] !="T":
            count+=1
    print(count)
'''
## Output
'''
with open("story.txt","r") as f:
    s=f.readlines()
    count=0
    for i in s:
        if i[0] !="T":
            count+=1
    print(count)
'''
<img width="918" height="67" alt="image" src="https://github.com/user-attachments/assets/6d857284-8cd4-40b1-9e27-87d1d3a7d949" />

## Result
