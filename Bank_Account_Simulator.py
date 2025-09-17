class Account:
    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

#کلاس و متدهای اون باید مستقل از ورودی/خروجی باشن تا بتونن در موقعیت‌های مختلف .(مثل تست، رابط کاربری گرافیکی، وب، یا حتی API) استفاده بشن.



#بهتره منطق حسابداری (اینجا یعنی افزایش موجودی) و نمایش پیام (دستور print) رو از هم جدا کنی.
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance
    
         #وقتی در برنامه شرایطی پیش میاد که ادامه دادن عملیات منطقی نیست یا اشتباهه، به جای اینکه برنامه بی‌خبر جلو بره یا خراب بشه، با raise یک خطا پرتاب می‌کنیم تا اون خطا توسط برنامه یا کاربر مدیریت بشه.
         #اجرای تابع همون لحظه متوقف می‌شه و بقیه خطوط بعد از raise (مثل self.balance += amount) دیگه اجرا نمی‌شن.
    
    def withdrawal(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.balance < amount:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        return self.balance
    
    def show_balance(self):
        return self.balance

    def __str__(self):
        return f"account({self.account_number}, name: {self.name}, balance: {self.balance})"

class Bank:
    def __init__(self):
        self.accounts = []

    def create_accounts(self, account_number, name, balance ) :
        new_account = Account(account_number, name, balance)
        self.accounts.append(new_account)
    
    def search_account_by_number(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        
        return None
    
    def transfer(self,account_number_from, account_number_to, amount):
        from_acc = self.search_account_by_number(account_number_from)
        to_acc = self.search_account_by_number(account_number_to)

        if from_acc is None:
            raise ValueError("From account not found")
        if to_acc is None:
            raise ValueError("To account not found")
        if from_acc.balance < amount:
            raise ValueError("Insufficient funds")

        from_acc.withdrawal(amount)
        to_acc.deposit(amount)

        
        
        return f"✅ {amount} transferred from {account_number_from} to {account_number_to}."
    
"""
#test:
acc = Account(586, "yeganeh", 500)
new_balance = acc.deposit(0) #raise
print(f"Deposit done. new balance: {new_balance}")
"""