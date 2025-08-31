from itertools import product
#problem 1
def dist(points):
    minu = min(points)
    maxu = max(points)
    return maxu-minu;


#problem 2
k, m = map(int, input().split())
lists = []

for _ in range(k):
    data = list(map(int, input().split()))
    lists.append(data[1:])

max_value = 0
for comb in product(*lists):
    value = sum(x**2 for x in comb) % m
    max_value = max(max_value, value)

print(max_value)

#problem 3

def find_consecutive_sum(n):
    if((n)%3 != 0):
        return None
    else:
        return (n//3-1,n//3,n//3+1)

# print(find_consecutive_sum(12))