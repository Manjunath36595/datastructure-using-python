n = [1, 2, 5, 1, 4, 3, 6, 5]
res = {}
for num in n:
    res[num] = res.get(num, 0) + 1
print(res)
