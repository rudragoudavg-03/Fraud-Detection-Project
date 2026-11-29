print("FRAUD DETECTION SYSTEM")

transaction_id = "T001"
amount = 500
location = "Belagavi"

print("Transaction ID:", transaction_id)
print("Amount:", amount)
print("Location:", location)

print("second transcation")

transaction_id = "T002"
amount = 80000
location = "Bengaluru"

print("Transaction ID:", transaction_id)
print("Amount:", amount)
print("Location:", location)

print("third transaction")

transaction_id = "T003"
amount = 150000
location = "Mumbai"

print("Transaction ID:", transaction_id)
print("Amount:", amount)
print("Location:", location)

import csv

file = open("transactions.csv", "r")

reader = csv.reader(file)

for row in reader:
    print(row)

file.close()
import csv

file = open("transactions.csv", "r")

reader = csv.DictReader(file)

for row in reader:
    if row["is_fraud"] == "1":
        print("FRAUD TRANSACTION")
        print("Transaction ID:", row["transaction_id"])
        print("Amount:", row["amount"])
        print("Location:", row["location"])

file.close()


import csv

total_transactions = 0
fraud_transactions = 0
normal_transactions = 0

file = open("transactions.csv", "r")

reader = csv.DictReader(file)

for row in reader:

    total_transactions = total_transactions + 1

    if row["is_fraud"] == "1":
        fraud_transactions = fraud_transactions + 1

    else:
        normal_transactions = normal_transactions + 1

file.close()

print("TOTAL TRANSACTIONS:", total_transactions)
print("FRAUD TRANSACTIONS:", fraud_transactions)
print("NORMAL TRANSACTIONS:", normal_transactions)
fraud_percentage = (fraud_transactions / total_transactions) * 100

print("FRAUD PERCENTAGE:", fraud_percentage, "%")

amount = 150000

if amount > 50000:
    print("SUSPICIOUS TRANSACTION")
else:
    print("NORMAL TRANSACTION")
#second transaction
transaction_id = "T002"
amount = 25000
location = "Belagavi"

print("\nTransaction ID:", transaction_id)
print("Amount:", amount)
print("Location:", location)

if amount > 50000:
    print("SUSPICIOUS TRANSACTION")
else:    print("NORMAL TRANSACTION")
transaction_id = "T003"
amount = 75000
location = "Bengaluru"

print("\nTransaction ID:", transaction_id)
print("Amount:", amount)
print("Location:", location)

if amount > 50000:
    print("SUSPICIOUS TRANSACTION")
else:
    print("NORMAL TRANSACTION")
