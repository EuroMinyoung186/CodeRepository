#include<vector>
#include<stdio.h>
#include<queue>

using namespace std;

typedef struct coordinate{
    int sx, sy, ex, ey;
}COORD;

int main(){
    int m, n, k;
    int number, sx, sy, ex, ey;
    COORD bus[5001];
    COORD target;
    queue<pair<int, int>> q;
    vector<int> node[5003];
    int visited[5003] = {0,};
    scanf("%d %d", &m, &n);
    scanf("%d", &k);
    for(int i=0; i<k; i++){
        scanf("%d %d %d %d %d", &number, &sx, &sy, &ex, &ey);
        if(sx > ex) swap(sx, ex);
        if(sy > ey) swap(sy, ey);
        bus[number] = {sx, sy, ex, ey};
    }
    scanf("%d %d %d %d", &target.sx, &target.sy, &target.ex, &target.ey);
    
    for(int i=1; i<=k; i++){
        for(int j=1; j<i; j++){
            if(bus[i].ex >= bus[j].sx && bus[i].sx <= bus[j].ex && bus[i].ey >= bus[j].sy && bus[i].sy <= bus[j].ey){
                
                node[i].push_back(j);
                node[j].push_back(i);
            }
        }
    }
    for(int i=1; i<=k; i++){
        if(bus[i].sx <= target.sx && bus[i].ex >= target.sx && bus[i].ey >= target.sy && bus[i].sy <= target.sy){
            node[5001].push_back(i);
            
        }
        if(bus[i].sx <= target.ex && bus[i].ex >= target.ex && bus[i].ey >= target.ey && bus[i].sy <= target.ey){
            node[i].push_back(5002);
        }
    }
    
    q.push({5001, 0});
    visited[5001] = 1;
    int find = 0;
    while(!q.empty()){
        auto [num, cnt] = q.front();
        
        q.pop();
        for(int next : node[num]){
            if(visited[next]) continue;
            if(next == 5002){
                printf("%d", cnt);
                find = 1;
                break;
            }
            visited[next] = 1;
            q.push({next, cnt+1});
        }
        if(find){break;}
    }
}