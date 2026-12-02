def tanga(coins, summa):
    dp = [float('inf')] * (summa + 1)
    dp[0] = 0

    for i in range(1, summa + 1):
        for coin in coins:
            if i >= coin:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    if dp[summa] == float('inf'):
        return -1

    return dp[summa]


coins = list(map(int, input("Tangalarni kiriting: ").split()))
summa = int(input("Kerakli summa: "))

print("Eng kam tangalar soni:", tanga(coins, summa))
