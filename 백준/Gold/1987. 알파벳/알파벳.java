import java.util.*;

public class Main {
    static int[] dx = {-1, 1, 0, 0};
    static int[] dy = {0, 0, -1, 1};

    static String[][] board;
    static int[] visited;
    static int R, C;
    static int max_count;

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        R = sc.nextInt();
        C = sc.nextInt();

        board = new String[R][C];
        visited = new int[26];
        max_count = 0;

        for (int i = 0; i < R; i++) {
            String s = sc.next();

            for (int j = 0; j < C; j++) {
                board[i][j] = String.valueOf(s.charAt(j));
            }
        }

        dfs(0, 0, 0);

        System.out.println(max_count);

        sc.close();
    }

    public static void dfs(int x, int y, int count) {
        count++;

        max_count = Math.max(max_count, count);

        visited[board[x][y].charAt(0) - 'A'] = 1;

        for (int i = 0; i < 4; i++) {
            int nx = x + dx[i];
            int ny = y + dy[i];

            if (nx < 0 || nx >= R || ny < 0 || ny >= C) {
                continue;
            }

            if (visited[board[nx][ny].charAt(0) - 'A'] == 0) {
                dfs(nx, ny, count);
            }
        }

        visited[board[x][y].charAt(0) - 'A'] = 0;
    }
}