from errors import AuthError, TransactionError
from eWallet import EWallet

if __name__ == "__main__":
    wallet = EWallet("User")
    print(f"Wallet has been created: {wallet.owner}")

    print("Attempting to withdraw funds from a blocked wallet...")
    try:
        wallet.withdraw(100)
    except AuthError as e:
        print(f"Access error: {e}\n")

    print("Unblocking wallet...")
    wallet.unlock()

    try:
        wallet.deposit(500)
        print(f"Account replenished. Current balance: {wallet.get_balance()}$\n")
    except Exception as e:
        print(e)

    try:
        wallet.withdraw(600)
    except TransactionError as e:
        print(f"Transaction error: {e} Current balance: {wallet.get_balance()}$ \n")

    try:
        wallet.deposit(-50)
    except TransactionError as e:
        print(f"Transaction error: {e}\n")