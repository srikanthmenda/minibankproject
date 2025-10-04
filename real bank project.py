from abc import ABC,abstractmethod

class Account(ABC):
    def __init__(self,account_no,holder_name,balance=0.0):
        self.account_no=account_no
        self.holder_name=holder_name
        self.__balance=balance
    @abstractmethod
    def deposit(self,amount):
        pass
    @abstractmethod
    def withdraw(self,amount):
        pass
    def get_balance(self):
        return self.__balance
    def update_balance(self,new_balance):
        self.__balance=new_balance
    def display(self):
        print(f" accno {self.account_no}, holder name {self.holder_name}, balance {self.get_balance()}")

class SavingAccount(Account):
    def __init__(self,account_no,holder_name,balance=0.0):
        super().__init__(account_no,holder_name,balance)
        
    
    def deposit(self,amount):
        if amount > 0:
            new_balance=self.get_balance()+amount
            self.update_balance(new_balance)
            print(f" Deposied {amount},new balance {self.get_balance()}")
    
    def withdraw(self,amount):
        if amount <= self.get_balance()-500:
            new_balance=self.get_balance()-amount
            self.update_balance(new_balance)
            print(f" withdraw{amount}, new balance{self.get_balance()}")
        
        else:
            print("withdrawl denied :minimum balance of 500rs must maintain")
    
        
class CurrentAccount(Account):
    def __init__(self,account_no,holder_name,balance=0.0):
        super().__init__(account_no,holder_name,balance)
        self.overdraft_limit=-5000
    def deposit(self,amount):
        if amount > 0:
            new_balance=self.get_balance()+amount
            self.update_balance(new_balance)
            print(f" Deposied {amount},new balance {self.get_balance()}")
    def withdraw(self,amount):
        if self.get_balance()-amount >= self.overdraft_limit:
            new_balance=self.get_balance()-amount
            self.update_balance(new_balance)
            print(f" withdraw{amount}, new balance{self.get_balance()}")
        else:
            print("overdraft limit exceeded")

class Bank:
    def __init__(self):
        self.accounts=[]

    def add_account(self,acc):
        self.accounts.append(acc)

    def show_allaccounts(self):
        for acc in self.accounts:
            acc.display()
    def find_account(self,account_no):
        for acc in self.accounts:
            if acc.account_no == account_no:
                return acc
        return none
    def transfer(self,from_acc_no,to_acc_no,amount):
        from_acc=self.find_account(from_acc_no)
        to_acc=self.find_account(to_acc_no)
        if from_acc and to_acc:
            from_acc.withdraw(amount)
            to_acc.deposit(amount)
        else:
            print("one or both accounts not found")
                

s1 = SavingAccount(101, "Srikanth", 2000)
c1 = CurrentAccount(102, "Manmadha", 1000)
bank = Bank()
bank.add_account(s1)
bank.add_account(c1)
bank.show_allaccounts()
acc=bank.find_account(102)
print(acc)
acc.display()
bank.transfer(101,102,500)
bank.show_allaccounts()


    
        
    

    
        
