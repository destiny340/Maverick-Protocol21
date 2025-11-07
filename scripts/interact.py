import os
from brownie import Contract, accounts
from dotenv  import load_dotenv
load_dotenv()

def main ():
    account = accounts.add(os.getenv("PRIVATE_KEY"))
    


    usdc_contract = Contract('0xac84acee7e38269dEA6b99fb9bea6Eb970836Bf2')
    defi_contract = Contract ('0xd370Ba6A3c8D2840EA608a4e271acd16fCc9a557')  
    print(f" Before function callcurrent usdc token deposit balance is {defi_contract.depositBalance(account)}")  

    usdc_contract.approve(defi_contract,10000,{"from": account}) 
    defi_contract.depositToken(10000, {"from": account})   

    print(f"After function call current usdc token deposit balance is {defi_contract.depositBalance(account)}")         

    defi_contract.withdraw(100, {"from": account})   

    print(f"After withdrawal current usdc token deposit balance is {defi_contract.depositBalance(account)}")             