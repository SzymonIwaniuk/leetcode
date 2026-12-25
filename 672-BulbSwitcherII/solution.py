
from collections import deque
from math import ceil

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # n <= 1000
        # presses <= 1000
        # Brute force 4**1000

        # How many vertex will has our graph?
        # - not directed graph
        # - 
        # n = 4
        # 0, 0, 0
        #    all       odd             even 
        # 1, 1, 1, 1 | 1, 0, 1, 0 |  0, 1, 0, 1 | 0, 1, 0, 0
        # 1, 0, 1, 1
        # pad sequences repeats every 2 and 3
        m = ceil(n / 6) * 6
        pad = m - n 
        # we can keep masks as binary number
        # 1111111 ...
        all_mask = ((1 << m) - 1) >> pad 
        # 10101010 ...
        # S = 2**(n-1) + 2**(n-3)
        odd_mask = (((1 << m) - 1) // 3 << 1) >> pad 
        # 010101010 ... 
        # S = 2**(n - 2) + 2**(n - 4) ...
        # 2S = 2**(n - 1)+ 2**(n - 3) ...
        # 4S = 2**n + 2**(n - 2) ...  
        # 6S = 2**n + 2**(n-1) + 2**(n-2) ...
        # S = 2**n + 2**(n-1) ... // 6
        # 2 bit seq
        # S = 2 ** (n - 1) + 2 ** (n - 3) ... 
        even_mask = (((1 << m) - 1) // 3) >> pad
        # 01001001 ... 
        # S = 2**(n - 2)+ 2**(n - 5) ...
        # 2S = 2**(n - 1) + 2**(n - 4) ...
        # 4S = 2**n + 2**(n - 2) ... 
        # 7S = 2**n + 2**(n-1) ... 
        # S = 2**n + 2**(n-1) ... // 7
        # 1001001
        # 3 bit seq
        j_mask = ((((1 << m) - 1) // 7) << 2) >> pad

        buttons = [lambda num: num ^ all_mask, lambda num: num ^ odd_mask,
        lambda num: num ^ even_mask, lambda num: num ^ j_mask]

        # 0000000
        possible_bulbs = {0}
        # O(1)
        for _ in range(min(presses, 4)):
            possible_bulbs = {
                button(bulbs)
                for bulbs in possible_bulbs
                for button in buttons
            }

        return len(possible_bulbs)





