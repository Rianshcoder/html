D1={}
print(D1)
D2={1:"apple", 2:"ball"}
print(D2)
D3={"name":"John", 1: [2,4,3]}
print(D3)
D4={"name":"Jack", "age":26}
print(D4["name"])
print(D4.get("age"))
D4["age"]= 27
print(D4)
D4["address"]= "E115116"
print(D4)
D4.pop("age")
print(D4)
print("Address :", D4.get("address"))
D4.clear()
print(D4)