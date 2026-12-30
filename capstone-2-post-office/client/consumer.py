import pulsar

SERVICE_URL = "pulsar://localhost:16650"
TOPIC = "persistent://lithium/month-end/calc-events"
SUBSCRIPTION = "analytics"

client = pulsar.Client(
    SERVICE_URL,
    logger=pulsar.ConsoleLogger(pulsar.LoggerLevel.Warn),
)
consumer = client.subscribe(
    TOPIC,
    subscription_name=SUBSCRIPTION,
    initial_position=pulsar.InitialPosition.Earliest,
)

print("waiting for messages, press Ctrl+C to stop")
try:
    while True:
        msg = consumer.receive()
        print("received:", msg.data().decode("utf-8"), "| id:", msg.message_id())
        consumer.acknowledge(msg)
except KeyboardInterrupt:
    print("stopping")
finally:
    client.close()