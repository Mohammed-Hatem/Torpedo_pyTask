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


# problem 4
dir = 90
x = input()
pos = list(map(int, x.split()))

for c in x:
    match c:
        case "R":
            dir -= 90
        case "L":
            dir += 90
        case "A":
            if dir % 360 == 0:
                pos[1] -= 1
            elif dir % 360 == 90:
                pos[0] += 1
            elif dir % 360 == 180:
                pos[1] += 1
            elif dir % 360 == 270:
                pos[0] -= 1

print(pos[0], pos[1])

#problem 5:



#problem 6
def function(num):
    rom = [
        (1000, 'M'),
        (900, 'CM'),
        (500, 'D'),
        (400, 'CD'),
        (100, 'C'),
        (90, 'XC'),
        (50, 'L'),
        (40, 'XL'),
        (10, 'X'),
        (9, 'IX'),
        (5, 'V'),
        (4, 'IV'),
        (1, 'I')
    ]
    roman = ''
    for value, symbol in rom:
        while num >= value:
            roman += symbol
            num -= value
    return roman


