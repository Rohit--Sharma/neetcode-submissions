class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        total_paths = [[0] * n for _ in range(m)]

        for i in range(m):
            total_paths[i][0] = 1
        for j in range(n):
            total_paths[0][j] = 1
        
        for i in range(1, m):
            for j in range(1, n):
                total_paths[i][j] = total_paths[i - 1][j] + total_paths[i][j - 1]
        
        return total_paths[-1][-1]