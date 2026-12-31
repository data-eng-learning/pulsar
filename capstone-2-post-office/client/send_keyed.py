import sys

import pulsar

SERVICE_URL = "pulsar://localhost:16650"
TOPIC = "persistent://lithium/month-end/type-test"

first = int(sys.argv[1])
last = int(sys.argv[2])

client = pulsar.Client(
    SERVICE_URL,
    logger=pulsar.ConsoleLogger(pulsar.LoggerLevel.Warn),
)
producer = client.create_producer(TOPIC)

for number in range(first, last + 1):
    key = f"customer-{(number - 1) % 4 + 1}"
    producer.send(f"message {number}".encode("utf-8"), partition_key=key)
    print("sent", number, "with key", key)

client.close()