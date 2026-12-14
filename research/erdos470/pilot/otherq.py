from universalq import run
import sys
if __name__=='__main__':
    assert __debug__
    for e in map(int,sys.argv[2:]):
        for j in range(1,102,2):run(sys.argv[1],e,j)
