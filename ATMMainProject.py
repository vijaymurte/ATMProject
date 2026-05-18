from ATMExcept import DepositError, WithDrawError,  InSffFundError
from ATMMenu import menu
from ATMOperations import deposit,withdraw,balenq
while(True):
    try:
        menu()
        ch=int(input("Enter Ur Choice:"))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositError:
                    print("\tDON'T TRY TO DEPOSIT -VE/ZERO VALUE")
                except ValueError:
                    print("\tDON'T ENTER ALNUMS,STRS AND SYMBOLS AS DEPOSIT AMOUNT")
            case 2:
                try:
                    withdraw()
                except WithDrawError:
                    print("\tDON'T TRY TO WITHDRAW -VE/ZERO VALUE")
                except  InSffFundError:
                    print("\tUr Account Does not Contain Suff Funds-Read Python Notes")
                except ValueError:
                    print("\tDON'T ENTER ALNUMS,STRS AND SYMBOLS AS WITHDRAW AMOUNT")
            case 3:
                balenq()
            case 4:
                print("Thx for using this Project")
                break
            case _:
                print("\tUR Selection of Operation is Wrong-try again")
    except ValueError:
        print("\tDON'T ENTER ALNUMS,STRS AND SYMBOLS FOR CHOICE:")