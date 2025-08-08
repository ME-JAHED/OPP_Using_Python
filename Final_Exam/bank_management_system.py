class Account:
    accounts_list=[]
    def __init__(self,name,email,address,account_type):
        self.account_number = len(self.accounts_list)+1
        self.name = name
        self.email = email
        self.address = address
        self.account_type = account_type
        self.balance = 0
        self.loan_count = 0
        self.loan_amount=0
        self.loan_status=True
        self.transactions = []
        Account.accounts_list.append(self)
    def deposit(self,amount):
        if amount>=0:
            self.balance+=amount
            self.transactions.append(f"Deposited amount {amount}")
            print(f'{self.name} Deposited {amount}')
        else:
            print('Invalid deposit amount')
    def withdraw(self,amount):
        if amount>=0 and amount<= self.balance:
            self.balance-=amount
            self.transactions.append(f"Withdraw amount {amount}")
            print(f'Withdrew {amount}')
        elif amount>self.balance:
            print("Withdrawal amount exceeded")
        else:
            print('Invalid withdrew amount')
    def available_balance(self):
        print(f"Available balance {self.balance}")
    def transactions_history(self):
        print(self.transactions)
    def transfer_money(self,send_account,amount):
        if amount <= 0:
            print("Give valid amount.")
        elif self.balance < amount:
            print("Not enough balance.")
        elif send_account not in Account.accounts_list:
            print("Account does not exist.")
        else:
            self.balance -= amount
            send_account.balance += amount
            self.transactions.append(f'Transferred {amount} to {send_account.name}')
            print(f'Transferred {amount} to {send_account.name}')
    def account_info(self):
        #for user in self.accounts_list:
         print(f"Account Name: {self.name}")
         print("Email Address:", self.email)
         print("Adddress:",self.address)
         print("Account Type:", self.account_type)
         print("Account Number:",self.account_number) 
                
    def take_loan(self,amount):
        if self.loan_count<2 and self.loan_status==True and amount>0:
            self.balance+=amount
            self.loan_amount+=amount
            self.loan_count+=1
            self.transactions.append(f'{self.name} take loan {amount} from bank')
        else:
            print("You can't take loan.")
        
class Admin:
    accounts=[]
    def __init__(self,name,password) -> None:
        self.name=name
        self.password=password
    def add_account(self,account):
        self.accounts.append(account)
    def show_accounts(self):
        for users in self.accounts:
         print(f"Name : {users.name}, Email : {users.email}, Adddress : {users.address}, Account type : {users.account_type}, Account No : {users.account_number}")
    def delet_account(self,account):
        if account in self.accounts:
            self.accounts.remove(account)
    def total_balance(self):
        total=sum(account.balance for account in self.accounts)
        print(f'Total balance of the bank {total}')
    def total_lone(self):
        total=sum(account.loan_amount for account in self.accounts)
        print(f'Total lone taken from the bank {total}')
    def disable_loan(self):
        for account in self.accounts:
            account.loan_status=False
        



user_1=Account('user_1','user@gmail.com','dhska','current')
user_1.deposit(1000)
user_1.take_loan(200)
user_1.available_balance()
user_2=Account('user_2','user@gmail.com','dhska','current')
user_2.deposit(1)
user_2.take_loan(100)
user_3=Account('user_3','user@gmail.com','dhska','current')
admin=Admin('admin',123)
admin.add_account(user_1)
admin.add_account(user_2)
admin.add_account(user_3)
admin.delet_account(user_3)
admin.total_balance()
admin.show_accounts()
admin.total_lone()
admin.disable_loan()
user_1.take_loan(1)
user_1.transactions_history()
user_1.transfer_money(user_2,1)
user_2.account_info()
