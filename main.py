def momo():
    amount = 1000
    pin = 2345
    print("Dial *170# ")
    ussd_code = input("Enter USSD code: ")
    print("6.Wallet")
    option = input("Select option: ")
    if option == "6":
        print("1. Check Balance")
        balance_option = input("Select option: ")
        if balance_option == "1":
            print("Enter Secret Pin: ")
            user_pin = int(input("Pin: "))
            if user_pin == pin:
                print("Your balance is ", amount)
            else:
                print("Incorrect Pin")
        else:
            print("Invalid Option")
    else:
        print("Invalid USSD CODE")


momo()
