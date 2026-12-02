class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        len_y = len(grid)
        len_x = len(grid[0])
        island_num = 0

        def bfs(y0,x0):
            q = collections.deque()
            q.append((y0,x0))
            while q:
                y , x = q.popleft()
                directions=[[1,0],[-1,0],[0,1],[0,-1]]

                for dy, dx in directions:
                    if ((y+dy) in range(len_y) and
                        (x+dx) in range(len_x) and
                        grid[y+dy][x+dx] == "1" ):
                        q.append((y+dy,x+dx))
                        grid[y+dy][x+dx] = "0"

        for y in range(len_y):
            for x in range(len_x):
                if grid[y][x] == "1" :
                    bfs(y,x)
                    island_num += 1

        return island_num