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

