
"""Kafka producer that sends fake real-estate events."""
import json
import time
from random import randint, random
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

def generate_event():
    return {
        "area_sqft": randint(600, 2500),
        "bhk": randint(1, 4),
        "bathrooms": randint(1, 3),
        "location_score": round(random() * 10, 2),
        "age_years": randint(0, 20),
    }

if __name__ == "__main__":
    while True:
        event = generate_event()
        producer.send("property_events", value=event)
        print("Sent:", event)
        time.sleep(1)
