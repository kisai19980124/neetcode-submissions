class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        y_len = len(grid)
        x_len = len(grid[0])
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        

        def bfs(q):
            t = 0
            while q:
                for _ in range(len(q)):
                    y1,x1 = q.popleft()
                    for dy,dx in directions:
                        y = y1 + dy
                        x = x1 + dx
                        if y in range(y_len) and x in range(x_len) and grid[y][x] == 1:
                            grid[y][x] = 2
                            q.append((y,x))
                if q:
                    t +=1
            return t
        q = collections.deque()
        for y in range(y_len):
            for x in range(x_len):
                if grid[y][x] == 2:
                    q.append((y,x))
        t = bfs(q)
        if any(1 in row for row in grid):
            return -1

        return t        