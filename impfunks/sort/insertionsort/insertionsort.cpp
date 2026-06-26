#include <bits/stdc++.h>

std::vector<int> insertionsort(std::vector<int> vec){
    int j;
    int n = vec.size();
    for(int i =0;i<n;i++){
        j = i;
        while(j>0 && vec[j] < vec[j-1]){
            std::swap(vec[j],vec[j-1]);
            j--;
            
        }
    }
    return vec;
}
int main(){
    std::vector<int> lst = {9,7,8,1,2,5,4,3,6};
    std::vector<int> nw = insertionsort(lst);
    for(int i: nw){
        std::cout<<i<<" ";
    }
    return 0;
}