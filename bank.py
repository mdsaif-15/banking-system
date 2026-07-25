import mysql.connector as mc

mydb = mc.connect(
    host="localhost",
    user="root",
    passwd="12345678",
    database="bankingSystem"
)

def newAccount(): # To insert data
    n = int(input("Enter how many data you want to enter: "))
    
    mycursor = mydb.cursor()   # create cursor once
    
    for i in range(n):
        accountNo = int(input("Enter Account Number : "))
        accountHolderName = input("Enter the name of account holder ")
        Address = input("Enter address of account holder ")
        balance = int(input("Enter the balance amount1 "))
        
        query = "INSERT INTO accounts(accountNO, accountHolderName, Address, balance) VALUES (%s, %s, %s, %s)"
        values = (accountNo, accountHolderName, Address, balance)

        mycursor.execute(query, values)

    mydb.commit()
    
    print("Data inserted successfully!")

#newAccount()


    


def deposit():
    accountNumber = int(input("enter the account number : "))
    depositAmount = int(input("enter the deposit amount : "))
    mycursor = mydb.cursor() 
    query = "select balance  from accounts where accountNo = %s"

    mycursor.execute(query,(accountNumber,))

    result = mycursor.fetchone()

    if result is None:
        print("Account not found!")
        return

    oldBalance = result[0]
    newBalance = depositAmount + oldBalance
    query = "UPDATE accounts SET balance = %s WHERE accountNO = %s"
    mycursor.execute(query,(newBalance,accountNumber))
    print("======Deposit successfully!=======")
    print("The deposit amount is : ",depositAmount)
    print("New Balance is ",newBalance)

    mydb.commit()

#deposit()
    
def withdraw():
    accountNumber = int(input("enter the account number : "))
    withdrawAmount = int(input("enter the withdraw amount : "))
    mycursor = mydb.cursor() 
    query = "select balance  from accounts where accountNo = %s"

    mycursor.execute(query,(accountNumber,))

    result = mycursor.fetchone()

    if result is None:
        print("Account not found!")
        return

    oldBalance = result[0]
    newBalance = oldBalance - withdrawAmount
    query = "UPDATE accounts SET balance = %s WHERE accountNO = %s"
    mycursor.execute(query,(newBalance,accountNumber))
    print("======withdraw successfully!=======")
    print("The deposit amount is : ",withdrawAmount)
    print("New Balance is ",newBalance)

    mydb.commit()

#withdraw()

def checkBalance():
    accountNumber = int(input("enter the account number : "))
    mycursor = mydb.cursor() 
    query = "select balance  from accounts where accountNo = %s"
    
    mycursor.execute(query,(accountNumber,))
    
    result = mycursor.fetchone()
    
    if result is None:
        print("Account not found!")
        return
    print("the balance is :",result[0])

checkBalance()
