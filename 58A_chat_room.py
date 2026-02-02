# https://codeforces.com/problemset/problem/58/A
# rating = 1000 (greedy)

s = str(input())
hello = "hello"
i = 0

for c in s:
    if c == hello[i]:
        i += 1
        if i == len(hello):
            break

print("YES" if i == len(hello) else "NO")