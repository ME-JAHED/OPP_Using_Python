





class Bank:
    def __init__(self) -> None:
        self.total_balance=0
        self.total_lone=0
        self.accounts_list=[]
        self.loan_status=True
    def create_account(self,name,email,address,account_type):
        account_no=len(User.accounts)+1
        account=User(name,email,address,account_type,account_no)
        self.accounts_list.append(account)
    def delete_account(self,account_no):
        if account_no in self.accounts_list:
            self.accounts_list.remove(account_no)
        else:
            print(f'{account_no} Not Found')
    def show_users(self):
        print(self.accounts_list)
    def total_balance(self):
        total=sum(account.balance for account in self.accounts_list)
        print(f'Total Balance {total}')
    def total_lone(self):
        total=sum(account.lone_amount for account in self.accounts_list)

class User:
    accounts=[]
    def __init__(self,name,email,address,account_type,account_no) -> None:
        self.name=name
        self.email=email
        self.address=address
        self.type=account_type
        self.balance=0
        self.lone_count=0
        self.lone_amount=0
        self.account_no=account_no
        User.accounts.append(self)
    
    def deposit(self,amount):
        if amount>=0:
            self.balance+=amount
        else:
            "Invalid amount"
    
    def withdraw(self,amount):
        if amount>=0:
            self.balance-=amount
        else:
            print("Withdrawal amount exceeded")
   
    def available_balance(self):
        print(f'Available Balance {self.balance}')
    def take_lone(self,lone_amount):
        if self.lone_count<=2:
            self.lone_amount+=lone_amount
            self.lone_count+=1
            self.balance+=lone_amount
        else:
            print('Lone limite exceeded')        
    
