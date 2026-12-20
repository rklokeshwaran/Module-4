with open("story.txt","r") as f:
    s=f.readlines()
    count=0
    for i in s:
        if i[0] !="T":
            count+=1
    print(count)