from pymongo import MongoClient
from datetime import datetime

RATE = 21.5  

with MongoClient("mongodb://localhost:27017") as client:
    db = client["electricity"]
    s, e = datetime(2025, 6, 30), datetime(2025, 7, 31)

    for cust in db.customers.find():
        meter = cust["meter_id"]
        readings = list(db.readings.find(
            {"meter_id": meter, "reading_date": {"$gte": s, "$lte": e}}
        ).sort("reading_date"))

        if len(readings) >= 2:
            units = readings[-1]["reading_value"] - readings[0]["reading_value"]
            total = round(units * RATE, 2)
            print(f"""
Bill
Customer Name: {cust['name']}
Consumer ID: {cust['customer_id']}
Units Consumed: {units:.1f} kWh
Rate per Unit: {RATE}
Total Bill: ₹{total}
""")
        elif len(readings) == 1:
            print(f"\nBill\nCustomer Name: {cust['name']}\nConsumer ID: {cust['customer_id']}\n Only one reading available — cannot compute bill.\n")
        else:
            print(f"\nBill\nCustomer Name: {cust['name']}\nConsumer ID: {cust['customer_id']}\n No readings found in this period.\n")
