
weight_values: list[int] =[102, 130, 140, 120, 90]

def isLightest(i, alle:list[int]) -> bool:
    for j in range(len(alle)):
        if alle[i] > alle[j]:
            return False
    return True

def min_weight_1(weights):
    """
    Entspricht MinWeight1:
    Gibt den Index der leichtesten Person zurück (0-basiert).
    """
    n = len(weights)
    for i in range(n):
        if isLightest(i, weights):
            return i
    return None  # falls Liste leer ist

def min_weight_2(weights):
    m= 0
    n = len(weights)
    for i in range(1,n):
        if weights[i] < weights[m]:
            m = i
    return m

print(min_weight_1(weight_values))
print(min_weight_2(weight_values))


