from ATMExcept import DepositError,WithDrawError,InSffFundError
bal=500.00 # here bal is called Global variables
def deposit():
    damt=float(input("Enter UR Deposit Amount:"))#chnace of raising ValueError
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("\tUr Account xxxxxx123 Credited with INR:{}".format(damt))
        print("\tUr Account xxxxxx123 Bal after desposit:{}".format(bal))

def withdraw():
    global bal
    wamt = float(input("Enter UR Withdraw Amount:"))  # chnace of raising ValueError
    if(wamt<=0):
        raise WithDrawError
    elif((wamt+500)>bal):
        raise InSffFundError
    else:
        bal=bal-wamt
        print("\tUr Account xxxxxx123 Debited with INR:{}".format(wamt))
        print("\tUr Account xxxxxx123 Bal after Withdraw:{}".format(bal))

def balenq():
    print("\tUr Account xxxxxx123 Bal:{}".format(bal))