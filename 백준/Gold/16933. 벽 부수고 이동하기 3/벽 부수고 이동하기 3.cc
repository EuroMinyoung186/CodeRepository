#include <iostream>
#include <queue>
#include <string>
#include <vector>
using namespace std;

struct State {
    int n, m, d, k, cnt;  
};

int N, M, K;
vector<string> miro;
bool visited[1000][1000][11][2];  
int dx[4] = {-1, 0, 1, 0};
int dy[4] = {0, -1, 0, 1};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> N >> M >> K;
    miro.resize(N);
    for (int i = 0; i < N; i++) cin >> miro[i];

    queue<State> q;
    int answer = 0;

    q.push({0, 0, 0, K, 1});   // 낮 : 0 / 밤 : 1
    visited[0][0][K][0] = true;

    while (!q.empty()) {
        auto [n, m, d, k, cnt] = q.front();
        q.pop();
        if (n == N - 1 && m == M - 1) {
            answer = cnt;
            break;
        }

        if (d == 0) {
            for (int i = 0; i < 4; i++) {
                int nn = n + dy[i], nm = m + dx[i];
                if (0 <= nn && nn < N && 0 <= nm && nm < M) {
                    if (k > 0 && !visited[nn][nm][k - 1][1] && miro[nn][nm] == '1') {
                        q.push({nn, nm, 1, k - 1, cnt + 1});
                        visited[nn][nm][k - 1][1] = true;
                    } else if (!visited[nn][nm][k][1] && miro[nn][nm] == '0') {
                        q.push({nn, nm, 1, k, cnt + 1});
                        visited[nn][nm][k][1] = true;
                    }
                }
            }
        } else {
            for (int i = 0; i < 4; i++) {
                int nn = n + dy[i], nm = m + dx[i];
                if (0 <= nn && nn < N && 0 <= nm && nm < M) {
                    if (!visited[nn][nm][k][0]) {
                        if (miro[nn][nm] == '0') {
                            q.push({nn, nm, 0, k, cnt + 1});
                            visited[nn][nm][k][0] = true;
                        }
                    }
                }
            }
            if (!visited[n][m][k][0]) {
                q.push({n, m, 0, k, cnt + 1});
                visited[n][m][k][0] = true;
            }
        }
    }

    cout << (answer ? answer : -1) << '\n';
    return 0;
}