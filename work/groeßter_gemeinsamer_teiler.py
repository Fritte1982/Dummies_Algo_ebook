"""Seite 37 Position 1237 von 11634
Den größten gemeinsamen Teiler von n und m aus n, m element aus natürlichen Zahlen
beachte: Alle Zahlen größer als n sind keine Teiler von n.


"""


def ggt(n:int, m:int)->int:
    t = 1
    for x in range(2, min(n,m)+1):
        if n % x == 0 and m % x == 0:
            t = x
    return t



def ggt2(n:int, m:int)->int:
    t = 1
    for x in range(2, min(n, m) + 1):
        if isDivsor(x, m) and isDivsor(x, n):
            t = x
    return t

def isDivsor(x:int, z:int)->bool:
    while z>0:
        z = z-x
    boolean = z == 0
    return boolean
