# 1-mashq
intervals = [[1,3],[2,6],[8,10]]

intervals.sort()
res = [intervals[0]]

for i in intervals[1:]:
    if i[0] <= res[-1][1]:
        res[-1][1] = max(res[-1][1], i[1])
    else:
        res.append(i)

print(res)
# 2-mashq
from collections import defaultdict

words = input().split()
d = defaultdict(list)

for w in words:
    key = "".join(sorted(w))
    d[key].append(w)

print(list(d.values()))
# 3-mashq
from collections import defaultdict

words = input().split()
d = defaultdict(list)

for w in words:
    key = "".join(sorted(w))
    d[key].append(w)

print(list(d.values()))
# 4-mashq
nums = list(map(int, input().split()))
dp = [1]*len(nums)

for i in range(len(nums)):
    for j in range(i):
        if nums[i] > nums[j]:
            dp[i] = max(dp[i], dp[j]+1)

print(max(dp))
# 5-mashq
nums = list(map(int, input().split()))
x = int(input())

l, r = 0, len(nums)-1

while l <= r:
    mid = (l+r)//2
    if nums[mid] == x:
        print(mid)
        break
    elif nums[mid] < x:
        l = mid+1
    else:
        r = mid-1
