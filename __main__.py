#problem 1
def dist(points):
    minu = min(points)
    maxu = max(points)
    return maxu-minu;

#problem 2

def find_consecutive_sum(n):
    if((n)%3 != 0):
        return None
    else:
        return (n//3-1,n//3,n//3+1)

print(find_consecutive_sum(12))