main_menu = [
    "1. Transfer Money",
    "2.Momo Pay & and Bills",
    "3.Airtime & Bundles",
    "4.Allow Cash Out",
    "5.Financial Services",
    "6.Wallet"
]

wallet_menu = [
    "1. Check Balance",
    "2.Allow Cash out",
    "3.My Approvals",
    "4.Report Fraud",
    "5.Statement",
    "6.Change & Reset pin"
]

account = {
    "balance": 10000000,
    "Pin": 2345,
}


def momo():
    print("Dial *170#")
    USSD_CODE = "*170#"
    ussd_code = input("Enter your USSD CODE:")
    if ussd_code == USSD_CODE:
        print("MTN MOMO")

        for menu in main_menu:
            print(menu)
    else:
        print("Invaild Code")
    options = input("Select your option: ")
    print("MTN MOMO")
    if options == "6":
        for items in wallet_menu:
            print(items)
    print("Selected option")
    selected_option = input("Enter Selected Option:")
    if selected_option == "1":
        print("Enter Pin")
        PIN = input("Enter pin:")
        for key, value in account.items():
            if value == 2345:
                print("Your Balance is:", account["balance"])


momo()
