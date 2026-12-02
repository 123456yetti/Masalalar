def zinapoya(n):
    if n <= 0:
        return 1

    a, b = 1, 1

    for i in range(2, n + 1):
        a, b = b, a + b

    return b


n = int(input("Zina soni = "))
print("Chiqish usullari:", zinapoya(n))
