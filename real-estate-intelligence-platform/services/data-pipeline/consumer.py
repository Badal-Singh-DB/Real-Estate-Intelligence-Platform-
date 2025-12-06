
"""Kafka consumer that prints events (placeholder for PostgreSQL / Redis writes)."""
import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "property_events",
    bootstrap_servers=["localhost:9092"],
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="real-estate-consumers",
)

if __name__ == "__main__":
    print("Listening for events...")
    for msg in consumer:
        event = msg.value
        # Here you would insert into PostgreSQL and/or MongoDB and maybe cache in Redis.
        print("Received event:", event)
