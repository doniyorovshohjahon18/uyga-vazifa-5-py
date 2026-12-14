user = {}
user["name"] = "Sardor"
user["age"] = 20
user["city"] = "Fergana"
user["email"] = "sardor@gmail.com"
user["job"] = "Developer"

print(user["name"])
user["age"] = 21
user["city"] = "Tashkent"
user["phone"] = "90-123-45-67"
del user["email"]

print(user)
