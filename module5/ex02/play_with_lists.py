#!/c/Users/User/AppData/Local/Programs/Python/Python313/python.exe

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = original_list.copy()

for i in original_list:
    if i > 5:
      new_list.append(i + 2)
print("Original List:", original_list)
print("New List:", new_list)
