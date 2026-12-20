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