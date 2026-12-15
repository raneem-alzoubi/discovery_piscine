#!/c/Users/User/AppData/Local/Programs/Python/Python313/python.exe

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = set()
for number in original_list:
    if number > 5:
        number+=2
        new_list.add(number)

print(original_list)
print(new_list)