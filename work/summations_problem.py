from helpers import  logging_wfs
""""" ebook: -> Seite 28 position 1040 von 11634
 Summiere alle  elemente aus natürlichen Zahlen größer 0 bis n
 bei n = 8, summ = 1 +2 + 3 + 4 + 5 + 6 + 7 +8 oder gauß ->sum = n/2 *(n+1)
"""
logger = logging_wfs.InitialLogging().set_up_logger_std("debug", logger_name=__name__).logger

def summ_iterative(n:int)->int:
    s = 0
    for i in range(1,n+1):
        s = s + i
    return s

def kleiner_gauß(n:int)->int:
    s = (n*(n+1))/2
    s= int(s)
    return s

logger.debug(kleiner_gauß(3))
logger.debug(kleiner_gauß(5))
logger.debug(summ_iterative(3))
logger.debug(summ_iterative(5))
