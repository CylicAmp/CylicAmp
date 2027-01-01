// Optional independent large-integer verification. Only one bit per odd
// candidate is stored; the cumulative prime sum needs at least 51 bits.
// g++ -O3 -std=c++17 igor_prime_index_verify_v29.cpp -o verify && ./verify
#include <cstdint>
#include <vector>
#include <iostream>
#include <stdexcept>
int main(){
  constexpr uint32_t limit=230000000, target=12612600;
  // Bit index n/2 represents odd number n (0/2=0, unused).
  const uint32_t odd_slots=(limit/2)+1;
  std::vector<uint8_t> composite((odd_slots+7)/8,0);
  auto get=[&](uint32_t i)->bool{return (composite[i>>3]>>(i&7))&1;};
  auto set=[&](uint32_t i)->void{composite[i>>3]|=uint8_t(1u<<(i&7));};
  for(uint64_t p=3;p*p<=limit;p+=2)
    if(!get(uint32_t(p/2)))
      for(uint64_t j=p*p;j<=limit;j+=2*p) set(uint32_t(j/2));
  uint32_t count=1, nth=2;
  uint64_t sum=2;
  for(uint32_t n=3;n<=limit;n+=2){
    if(get(n/2)) continue;
    ++count; sum+=n; nth=n;
    if(count==target) break;
  }
  std::cout<<"count="<<count<<" prime="<<nth<<" prime_sum="<<sum
           <<" prime_root="<<(nth%9)<<" sum_root="<<(sum%9)
           <<" prefix_root="<<((sum-nth)%9)<<" sieve_bytes="<<composite.size()<<"\n";
  if(count!=target || nth!=229424353u || sum!=1404474271876429ull)
    throw std::runtime_error("Prime-index or prime-sum result disagreed");
}
