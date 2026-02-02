for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))

    sorted_a = sorted(a)

    if a == sorted_a:
        print(-1)
    else:
        k = float("inf")
        for i in range(n):
            if a[i] != sorted_a[i]:
                ans = max( a[i] - sorted_a[0],sorted_a[n-1] - a[i])
                k = min(k, ans)
        print(k)