#define main replay_entry
#include "replaybox.cpp"
#undef main
// Direct replay of 3^2. No local exclusions or sieve table needed beyond Jacobi.
int main(){
 for(int p:{17,19})for(int E:{7,11}){
  e=E;symbol=-2*e;known.clear();
  cout<<p<<" "<<E<<" cumulative"<<endl;
  search({{3,2},{5,-2},{p,-2}});
  report("complete");
 }
}
