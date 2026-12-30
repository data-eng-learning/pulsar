import pulsar

SERVICE_URL = "pulsar://localhost:16650"
TOPIC = "persistent://lithium/month-end/calc-events"

client = pulsar.Client(SERVICE_URL,
                        logger=pulsar.ConsoleLogger(pulsar.LoggerLevel.Warn),
                        )
producer = client.create_producer(TOPIC)

for num in range(1,4):
    text = f"calc finished, 840 ms, model X (event {num})"
    message_id = producer.send(text.encode("utf-8"))
    print("sent event", num, "message id:", message_id)

client.close()