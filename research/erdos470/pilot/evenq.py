from universalq import run
import sys
if __name__=='__main__':
    assert __debug__
    for e in (2,6,14,18,22,26):
        for j in range(1,102,2):run(sys.argv[1],e,j)
