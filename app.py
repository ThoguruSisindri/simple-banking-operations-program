#operations
operations = (
    "1. Balance\n",
    "2. Withdraw\n",
    "3. Deposite\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Logout"
)

# accounts_table
accounts = {
    123456:"3049",
    986676:"4967"
    }


# user_details table
user_details = {
    123456 : ["Sisindri",2000, "thogurusisindri10@gmail.com"],
    986676 : ["Vishnu", 5000, "vishnu1234@gmail.com"]
    }

# login function 
def login(user_name:int, password:str):
    if user_name in accounts:
        if accounts[user_name] == password:
            print("Successfully logged into online netbanking")
            return True
        else:
            print("Check your user credientials")

    else:
        print("User not found")
    return False
    


# operations functions creation
# balance function creation
def balance(user_name:int):
    # check user is present in users table
    if user_name in user_details:
        amount = user_details[user_name][1]
        print(f"Current balance is {amount}")
    else:
        print("User not found")
    

# withdraw function creation 
def withdraw(user_name:int, withdraw_amount:int):
     # check user is present in users table
    if user_name in user_details:
        amount = user_details[user_name][1]
        if withdraw_amount <= amount:
            user_details[user_name][1] -= withdraw_amount
            print(f"Successfully withraw your amount {withdraw_amount}")
            print(f"Current balance is {user_details[user_name][1]}")
        else:
            print("Insufficient amount")
    else:
        print("User not found")
   
    

# deposite function creation
def deposite(user_name: int, deposite_amount:int):
    # check user is present in users table
    if user_name in user_details:
        user_details[user_name][1] += deposite_amount
        print(f"Current balance is {user_details[user_name][1]}")
    else:
        print("User not found")
    
    

# Transfer function creation 
def transfer(user_name:int, to_account : int, transfer_amount: int):
    # check user is present in users table
    if user_name in user_details:
        if to_account in user_details:
            amount = user_details[user_name][1]
            if transfer_amount <= amount:
                user_details[user_name][1] -= transfer_amount
                user_details[to_account][1] += transfer_amount
                print(f"Current balance is {user_details[user_name][1]}")
            else:
                print(f"Insufficient amount in {user_name}")
        else:
            print(f"{to_account} User not found")
    else:
        print(f"{user_name} User not found")

# mini statement function creation
def history(user_name: int):
    print("Development under processing....")
    

# logout function creation
def logout():
     print("User successfully  logout page") 
     exit()
     


# main function
if __name__ == "__main__":
    print("Welcome to online netbanking")
    account = int(input("Enter your account number: "))
    password = input("Enter your password: ")
    if login(user_name = account, password= password):
        while True:
            print(*operations)
            choice = int(input("Select your operation: "))
            
            if choice == 1:
                balance(user_name = account)
            elif choice == 2:
                amount = int(input("Enter your withdraw amount: "))
                withdraw(user_name=account, withdraw_amount=amount)
            elif choice == 3:
                amount = int(input("Enter your deposite amount: "))
                deposite(user_name=account, deposite_amount=amount)
            elif choice == 4:
                receiver_account = int(input("Enter your sender account number: "))
                amount = int(input("Enter your transfer  amount: "))
                transfer(user_name=account,to_account=receiver_account, transfer_amount=amount)
            elif choice == 5:
                history(user_name=account)
            elif choice == 6:
                logout()
        else:
            print("Enter between 1-6 ")