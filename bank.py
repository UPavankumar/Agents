import json                          # Used to read/write account storage
import uuid                          # Used for unique transaction ids
from datetime import datetime       # Used for transaction timestamps

FILE="state/accounts.json"
LEDGER="state/ledger.json"          # Transaction ledger file


def load():                         # Load account balances
    
    with open(FILE) as f:          
        return json.load(f)


def save(data):                     # Save balances
    
    with open(FILE,"w") as f:
        json.dump(data,f,indent=2)


def record_ledger(txid,sender,receiver,amount):   # Double entry ledger writer with defensive loading

    try:                                           # Try loading ledger safely

        with open(LEDGER,encoding="utf-8-sig") as f:   # utf-8-sig removes BOM if present
            
            ledger=json.load(f)                   # Parse ledger JSON

            if not isinstance(ledger,list):       # Validate structure
                
                ledger=[]                         # Reset if corrupted

    except Exception:                             # If file empty / corrupt / unreadable
        
        ledger=[]                                 # Initialize clean ledger

    timestamp=str(datetime.utcnow())              # Generate UTC timestamp

    ledger.append({                               # Debit entry
        
        "txid":txid,
        "account":sender,
        "type":"DEBIT",
        "amount":amount,
        "time":timestamp

    })

    ledger.append({                               # Credit entry
        
        "txid":txid,
        "account":receiver,
        "type":"CREDIT",
        "amount":amount,
        "time":timestamp

    })

    with open(LEDGER,"w",encoding="utf-8") as f:  # Save ledger safely
        
        json.dump(ledger,f,indent=2)

        

def transfer(sender,receiver,amount):   # Main banking transfer

    data=load()                         # Load balances

    if sender not in data:
        return False,"INVALID_SENDER"

    if receiver not in data:
        return False,"INVALID_RECEIVER"

    if amount <= 0:
        return False,"INVALID_AMOUNT"

    if data[sender] < amount:
        return False,"INSUFFICIENT_FUNDS"

    txid=str(uuid.uuid4())             # Generate unique transaction id

    sender_old=data[sender]            # Store old balance for rollback
    receiver_old=data[receiver]

    data[sender]-=amount               # Debit
    data[receiver]+=amount             # Credit

    if data[sender] < 0:               # Atomic safety check
        
        data[sender]=sender_old
        data[receiver]=receiver_old
        
        return False,"FAILED_ATOMICITY"

    record_ledger(txid,sender,receiver,amount)   # Write ledger entries

    save(data)                         # Persist balances

    receipt={                          # Structured transaction receipt
        
        "txid":txid,
        "from":sender,
        "to":receiver,
        "amount":amount,
        "sender_balance":data[sender],
        "receiver_balance":data[receiver],
        "status":"SUCCESS"

    }

    return True,receipt                # Return transaction result