#include <bits/stdc++.h>


std::vector<int> selectionsort(std::vector<int> vec){
    int n = vec.size();
    int mpos,temp;
    for(int i =0;i<n-1;i++){
        mpos = i;
        for(int j = i+1;j<n;j++){
            if(vec[j]<vec[mpos]){
                mpos = j;
            }
        }
        std::swap(vec[i],vec[mpos]);

    }
    return vec;
}

std::vector<int> reversearr(std::vector<int> vec){
    int n = vec.size();
    std::vector<int> rev(n);
    
    for(int i = 0 ;i < n;i++){
        rev[i] = vec[n-i-1];
    }
    return rev;
}
int main(){
    std::vector<int> lst = {9,7,8,1,2,5,4,3,6};
    std::vector<int> nw = selectionsort(lst);
    for(int i: nw){
        std::cout<<i<<" ";
    }
    std::cout<<"\n";
    std::vector<int> rv = reversearr(nw);
    for(int i: rv){
        std::cout<<i << " ";
    }
    return 0;
}
