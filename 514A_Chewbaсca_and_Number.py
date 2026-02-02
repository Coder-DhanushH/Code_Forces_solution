num = str(input())
res = ""

for i in range(len(num)):
    if i == 0 and num[i] == "9":
        res += "9"
    elif int(num[i]) < 9 -int(num[i]):
        res += num[i]
    else:
        res += str(9 - int(num[i]))
print(res)