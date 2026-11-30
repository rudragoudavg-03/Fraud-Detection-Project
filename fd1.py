
import csv

print("=" * 50)
print("          FRAUD DETECTION SYSTEM")
print("=" * 50)

FRAUD_AMOUNT_LIMIT = 50000
HIGH_RISK_LOCATION = "Mumbai"

total_transactions = 0
fraud_transactions = 0
normal_transactions = 0
suspicious_transactions = 0
duplicate_transactions = 0


seen_transaction_ids = set()

try:
    with open("transactions.csv", "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        required_columns = [
            "transaction_id",
            "amount",
            "location",
            "is_fraud"
        ]

        if not reader.fieldnames or not all(
            column in reader.fieldnames for column in required_columns
        ):
            print("ERROR: Incorrect CSV column names.")

        else:
            print("\nTRANSACTION DETAILS")
            print("-" * 50)

            for row in reader:

                transaction_id = row["transaction_id"].strip()
                location = row["location"].strip()

                try:
                    amount = float(row["amount"])
                except ValueError:
                    print("Invalid amount. Skipping transaction.")
                    continue

                fraud_status = row["is_fraud"].strip()

                if fraud_status not in ["0", "1"]:
                    print("Invalid fraud status. Skipping transaction.")
                    continue

                total_transactions += 1

                print("\nTransaction ID:", transaction_id)
                print("Amount:", amount)
                print("Location:", location)

            
                if transaction_id in seen_transaction_ids:
                    duplicate_transactions += 1
                    print("DUPLICATE TRANSACTION ID")
                else:
                    seen_transaction_ids.add(transaction_id)

                
                if fraud_status == "1":
                    fraud_transactions += 1
                    print("KNOWN FRAUD TRANSACTION")
                else:
                    normal_transactions += 1
                    print("NORMAL TRANSACTION (DATASET LABEL)")

                
                if amount > FRAUD_AMOUNT_LIMIT or location.lower() == HIGH_RISK_LOCATION.lower():
                    suspicious_transactions += 1
                    print("SUSPICIOUS TRANSACTION")
                else:
                    print("NO SUSPICIOUS RULE TRIGGERED")

    
    print("\n" + "=" * 50)
    print("          FRAUD ANALYSIS REPORT")
    print("=" * 50)

    print("TOTAL TRANSACTIONS:", total_transactions)
    print("FRAUD TRANSACTIONS:", fraud_transactions)
    print("NORMAL TRANSACTIONS:", normal_transactions)
    print("SUSPICIOUS TRANSACTIONS:", suspicious_transactions)
    print("DUPLICATE TRANSACTION IDs:", duplicate_transactions)

    if total_transactions > 0:
        fraud_percentage = (
            fraud_transactions / total_transactions
        ) * 100

        print("FRAUD PERCENTAGE:", round(fraud_percentage, 2), "%")
    else:
        print("No valid transactions found.")

    print("=" * 50)
    print("          ANALYSIS COMPLETED")
    print("=" * 50)

except FileNotFoundError:
    print("ERROR: transactions.csv file not found.")

except PermissionError:
    print("ERROR: Permission denied.")

