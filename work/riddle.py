

def riddle(n, m):
    x =n
    y= m
    p=0
    while x>=1:
        if x%2==0:
            x = x//2
        else:
            p = p +y
            x = (x-1)/2
        y = 2 *y
    return p

print(riddle(4, 5))
