
# Summiere alle n element aus natürlichen Zahlen größer 0 bis n
# bei n = 8,  summ = 1 +2 + 3 + 4 + 5 + 6 + 7 +8 oder gauß ->sum = n/2 *(n+1)


def summ_iterative(n:int)->int:
    s = 0
    for i in range(1,n+1):
        s = s + i
    return s
