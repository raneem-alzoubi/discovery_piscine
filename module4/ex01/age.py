#!/c/Users/User/AppData/Local/Programs/Python/Python313/python.exe
user_input = input("Please tell me your age: ")
print(f"You are currently {user_input} years old.")
i = 10
while i <= 30:
   print(f"In {i} years, you will be {int(user_input) + i} years old.")
   i += 10