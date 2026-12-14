"""Enumerate at most five distinct odd primes without the published size cutoff."""
import six_distinct

def verify():
    previous=six_distinct.B
    try:
        six_distinct.B=0
        for r in range(1,6):
            six_distinct.stats.clear()
            pending=six_distinct.tree(3,r,(),skip_anchors=False,all_parity_moduli=True)
            assert not pending
            print(r,dict(six_distinct.stats),flush=True)
    finally:
        six_distinct.B=previous

if __name__=='__main__':verify()
