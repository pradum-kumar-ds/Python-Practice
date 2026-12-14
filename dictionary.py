info = {
    "name" : "pradum",
    "cgpa" : 9.6,
    "marks" : [87, 78, 98], #this is type of list
    "age" : 21,
    "hight" : 5.6,
    "tub" : (65, 67, 65, 87),
}
print(type(info))
print(info.get(("name"))) # to assing add new value
print(info["name"])
print(info["cgpa"])


# Nested dictionaries

studant ={
    "name" : "pradum kumat",
    "class" : " B.tech",
    "score" :{
        "dsa" : "76",
        "phy" : "67",
        "ML" : "96"
   }
}
print("the info of a pradum kumar ", studant)

research = {
    "studant name" : "pradum kumar",
    "class" : "B.tech",
    "research" : {
        "AGI" : "gold medal winear",
        "ML" : 94,
        "deep learning" : 67

    
    }
}
print("This is ML research score", research["research"]["ML"])
# type casting
print(list(research.keys()))
print(research.get("research"))
