no_of_piles = int(input())
no_worms = list(map(int,input().split()))
juicy_worms = int(input())
q = list(map(int,input().split()))

sum = 0
sum_list = []

for i in range(no_of_piles):
    sum += no_worms[i]
    sum_list.append(sum)

for label in q:
    l, r = 0, no_of_piles - 1
    toPrint = r

    while l <= r:
        mid = (r + l) // 2
        if sum_list[mid] >= label:
            toPrint = mid
            r = mid - 1
        else:
            l = mid + 1
    print(toPrint + 1)