from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

products = ["Laptop", "Phone", "Tablet", "Headphones"]

print("Sending orders...")

for i in range(10):
    order = {
        "order_id": i + 1,
        "product": random.choice(products),
        "price": random.randint(100, 1000)
    }

    producer.send("orders", order)
    print("Sent:", order)

    time.sleep(2)

producer.flush()