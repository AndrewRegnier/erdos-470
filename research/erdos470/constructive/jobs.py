from feasibility import core,greedy
def job(tag,F,n,lim):
 m,s,H=core(F)
 print(tag,m,s,max(F[-1][0],max(H)),n,lim,*H,0)
if __name__=='__main__':
 job('rough5',greedy(5,2),1,5000)
 job('rough5b',[(5,1),(7,1),(11,1),(13,2),(17,1),(19,2),(23,1),(29,4),(47,1)],1,5000)
 job('A',[(3,4),(5,2),(13,1)],3,2000)
 job('B',[(3,2),(5,2),(11,2)],3,2000)
