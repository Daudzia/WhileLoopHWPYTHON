num = int(input("Enter a number: "))
if num == 0:
    count = 1
else:
    count = 0
    temp_num = abs(num)
    while temp_num > 0:
        temp_num = temp_num // 10
        count += 1
print(f"Total number of digits: {count}")