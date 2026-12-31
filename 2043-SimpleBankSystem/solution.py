class Bank:
    # 1 to n accounts
    def __init__(self, balance: list[int]):
        self.accounts = balance
        self.n = len(balance)
        self.check_acc = lambda a: a >= 1 and a <= self.n 
 
    def transfer(self, account1: int, account2: int, money: int) -> bool:
        # 1 <= a, b <= n
        # a to b if balance[a-1] >= money
        # O(1)
        if self.check_acc(account1) and self.check_acc(account2):
            if self.accounts[account1- 1] >= money:
                self.accounts[account1 - 1] -= money
                self.accounts[account2 - 1] += money
                return True
        return False

    def deposit(self, account: int, money: int) -> bool:
        # 1 <= a, b <= n
        # O(1)
        if self.check_acc(account):
            self.accounts[account - 1] += money
            return True
        return False

    def withdraw(self, account: int, money: int) -> bool:
        # 1 <= a, b <= n
        # balance[a-1] >= money
        # O(1)
        if self.check_acc(account) and self.accounts[account - 1] >= money:
            self.accounts[account - 1] -= money
            return True
        return False

    

# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)
