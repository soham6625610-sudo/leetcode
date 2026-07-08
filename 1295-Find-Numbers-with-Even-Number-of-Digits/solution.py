nums = [12, 345, 2, 6, 7896]

no_ofeven_nums = 0

for number in nums:
    if len(str(number)) % 2 == 0:
        no_ofeven_nums += 1

print(no_ofeven_nums)