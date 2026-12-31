import pulsar

SERVICE_URL = "pulsar://localhost:16650"
TOPIC = "persistent://lithium/month-end/failure-test"

client = pulsar.Client(
    SERVICE_URL,
    logger=pulsar.ConsoleLogger(pulsar.LoggerLevel.Warn),
)
producer = client.create_producer(TOPIC)

for text in ["good 1", "BAD 1", "good 2"]:
    producer.send(text.encode("utf-8"))
    print("sent:", text)

client.close()