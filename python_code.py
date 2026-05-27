account = {
    "owner"  : "Mostafa",
    "balance": 5000,
    "pin"    : 1234,
    "attempts": 0
}


attempts = 0

while attempts < 3:
    pin = int(input("Input your PIN: "))
    if pin == 1234:
        #correct - break out
        break
    else: 
        attempts +=1
        remaining = 3 - attempts
    print(f"Wrong ! You have only {remaining} attempts to try.")

if attempts == 3:
    print("Card blocked.")

while True:              # keep showing menu forever
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    Choose = input("What do you want ? 1/2/3/4 ")
    if Choose == '1':
     print(f'Balance : {account["balance"]}')
    elif Choose == '2':
     deposit = int(input('add balance: '))
     account["balance"] += deposit ##after adding new balance is not updating
     print(f'Your NEW Balance is: {account["balance"]}')

    elif Choose =="3":
     withdraw = int(input("Withdraw: "))
     if withdraw <= 0:
         print("Invalid amount")
     elif withdraw > account["balance"]:
         print("Not sufficient balance!")
     else:
         account["balance"] -= withdraw
         print(f'Your NEW Balance is: {account["balance"]}')

    else: break
    print("=="*20)
    








