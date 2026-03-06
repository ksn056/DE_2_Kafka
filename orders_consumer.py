from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "orders",
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    group_id="order-group",
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

print("Waiting for orders...")

for message in consumer:
    order = message.value
    print(f"Received Order: {order}")