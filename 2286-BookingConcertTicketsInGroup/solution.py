import math

class BookMyShow:
    """
    scatter - check if we can allocate group + allocate

    gather - allocate group
        - choose row and seat (column) to allocate
        - go through all rows to maxRow O(n)
        - seg tree over rows -> O(log n)

    data structure
    Segment tree + max_free/min_used for gather

    0. n = 3, m = 2, free = 6
            0

    1. allocate 2 seats (r0)
        free = 4
            2
        2   0
        2   0

    2. allocate 1 seat (r1)
        free = 3
            3
        3   0
        2   1

    3. allocate 4 seats - false
        free = 3 < 4
            3
        3   0
        2   1

    4. allocate 3 seats (scatter: r1 + r2)
        free = 0
            6
        4   2
        2   2
    """

    def __init__(self, n: int, m: int):
        self.n = n
        self.seats = m
        # 8 4 2 1 sum = 15 
        # 7 4 2 1
        # 16 8 4 2 1
        self.leaves = 2 ** math.ceil(math.log2(n))
        self.size = self.leaves * 2 - 1
        self.nodes = [[0, 0] for _ in range(self.size)]
        self.last_seat = [0] * self.leaves
        self.left = lambda i: 2 * i + 1
        self.right = lambda i: 2 * i + 2
        self.parent = lambda i: (i - 1) // 2 # working 
        self.row = lambda idx: idx - self.leaves + 1
        self.build_st()
        # 14 - 8 + 1 = 7 correct
    def gather(self, k: int, maxRow: int) -> list[int]:
        cur = 0
        if self.nodes[cur][1] < k:
            return []

        while cur < self.size - self.leaves:
            l, r = self.left(cur), self.right(cur)

            if self.nodes[l][1] >= k:
                cur = l
            else:
                cur = r
        
        row = self.row(cur)
        if row > maxRow:
            return []
        col = self.last_seat[row]
        self.last_seat[row] += k
        self.nodes[cur][0] -= k
        self.nodes[cur][1] -= k
        self.update_st(cur)
        return [row, col]

    def scatter(self, k: int, maxRow: int) -> bool:
        idx = self.size - self.leaves + maxRow
        free = self.nodes[idx][0]
        while idx != 0:
            if idx % 2 == 0:
                free += self.nodes[idx - 1][0]
            idx = self.parent(idx)
        if free < k:
            return False

        stack = [(0, k)]

        while stack:
            idx, people = stack.pop()
            if idx < self.size - self.leaves:
                l, r = self.left(idx), self.right(idx)
                if people > self.nodes[l][0]:
                    stack.append((r, people - self.nodes[l][0]))
                if self.nodes[l][0] > 0:
                    stack.append((l, min(people, self.nodes[l][0])))
            else:
                self.last_seat[self.row(idx)] += people
                self.nodes[idx][0] -= people
                self.nodes[idx][1] -= people
                self.update_st(idx)
        return True
        
    def build_st(self) -> None:
        for i in range(self.size - self.leaves, self.size - self.leaves + self.n):
            self.nodes[i] = [self.seats, self.seats]

        for i in range(self.size - 1, 0, -1):
            p = self.parent(i)
            self.nodes[p][0] += self.nodes[i][0]
            self.nodes[p][1] = max(self.nodes[p][1], self.nodes[i][1])

    def update_st(self, idx) -> None:
        while idx != 0:
            idx = self.parent(idx)
            l, r = self.left(idx), self.right(idx)
            self.nodes[idx][0] = self.nodes[l][0] + self.nodes[r][0]
            self.nodes[idx][1] = max(self.nodes[l][1], self.nodes[r][1])
