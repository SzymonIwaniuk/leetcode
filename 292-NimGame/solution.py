
class Solution:
    def canWinNim(self, n: int) -> bool:
        # strategy 
        # 1 -> win
        # 2 ->  win
        # 3 -> win
        # 4 -> lose 
        # 5 -> win me: 1 friend: 1-3  me: win 
        # 6 -> win
        # 7 -> win 
        # I lose everytime when there is 4 stones on heap and it's my turn
        # 4k k = 1, 2, 3 ... I lose
        # 1. Shrink the problem
        # 2. Spot the pattern
        # 3. Flip your perspective
        # 4. Look for symmetry and invariants
        # 5. Test edge cases
        
        if n % 4 == 0:
            return False
        return True
