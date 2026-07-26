import mysql.connector as mc

mydb = mc.connect(
    host="localhost",
    user="root",
    passwd="12345678",
    database="bankingSystem"
)

def newAccount(): # To insert data
    n = int(input("Enter how many Account you want to create : "))
    
    mycursor = mydb.cursor()   # create cursor once
    
    for i in range(n):
        accountNo = int(input("Enter Account Number: "))
        accountHolderName = input("Enter the name of account holder: ")
        Address = input("Enter address of account holder: ")
        balance = int(input("Enter the balance amount: "))
        password = input("create a password : ")
        
        query = "INSERT INTO accounts(accountNO, accountHolderName, Address, balance,password) VALUES (%s, %s, %s, %s,%s)"
        values = (accountNo, accountHolderName, Address, balance,password)

        mycursor.execute(query, values)

    mydb.commit()
    
    print("Account created successfully!")

#newAccount()


    


def deposit():
    accountNumber = int(input("enter the account number: "))
    password = input("Enter the password: ")
    mycursor = mydb.cursor() 
    query = "select password from accounts where accountNo = %s"
        
    mycursor.execute(query,(accountNumber,))
        
    result = mycursor.fetchone()

    passwd = result[0]
    if result is None:
        print("Account not found!")
        return

    if (password == passwd ):

        depositAmount = int(input("enter the deposit amount : "))
        mycursor = mydb.cursor() 
        query = "select balance  from accounts where accountNo = %s"

        mycursor.execute(query,(accountNumber,))

        result = mycursor.fetchone()

        

        oldBalance = result[0]
        newBalance = depositAmount + oldBalance
        query = "UPDATE accounts SET balance = %s WHERE accountNO = %s"
        mycursor.execute(query,(newBalance,accountNumber))
        print("======Deposit successfully!=======")
        print("The deposit amount is : ",depositAmount)
        print("New Balance is ",newBalance)
    else:
        print("!!worng password ! fuck off!!")

    mydb.commit()

#deposit()
    
def withdraw():
    accountNumber = int(input("enter the account number: "))
    password = input("Enter the password: ")
    mycursor = mydb.cursor() 
    query = "select password from accounts where accountNo = %s"
            
    mycursor.execute(query,(accountNumber,))       
    result = mycursor.fetchone()

    if result is None:
        print("Account not found!")
        return
    
    if (password == result[0] ):

        withdrawAmount = int(input("enter the withdraw amount : "))
        mycursor = mydb.cursor() 
        query = "select balance  from accounts where accountNo = %s"

        mycursor.execute(query,(accountNumber,))

        result = mycursor.fetchone()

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
    accountNumber = int(input("enter the account number: "))
    password = input("Enter the password: ")
    mycursor = mydb.cursor() 
    query = "select password from accounts where accountNo = %s"
                
    mycursor.execute(query,(accountNumber,))       
    result = mycursor.fetchone()
    
    if result is None:
        print("Account not found!")
        return
        
    if (password == result[0] ):
        mycursor = mydb.cursor() 
        query = "select balance  from accounts where accountNo = %s"
        
        mycursor.execute(query,(accountNumber,))
        
        result = mycursor.fetchone()

        print("the balance is: ",result[0])

    else:
        print("!!worng password ! fuck off!!")
    
        

    mydb.commit()

#checkBalance()

while(True):
    print("1). To create new account.")
    print("2). To deposit.")
    print("3). To withdrow.")
    print("4). To chack balance.")

    a = input("Enter your choice: ")
    try:
        n = int(a)
    except:
        print("enter valid input!!!")

    if(n==1):
        newAccount()
        break
    elif(n==2):
        deposit()
        break
    elif(n==3):
        withdraw()
        break
    elif(n==4):
        checkBalance()
        break
    else:
        print("invalid input.")
        print("Enter number 1 to 4 only")
        print("Try again")
