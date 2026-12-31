import time

import pulsar

SERVICE_URL = "pulsar://localhost:16650"
TOPIC = "persistent://lithium/month-end/failure-test"
DEAD_LETTER_TOPIC = "persistent://lithium/month-end/failure-test-dlq"
SUBSCRIPTION = "failure-demo-dlq"

client = pulsar.Client(
    SERVICE_URL,
    logger=pulsar.ConsoleLogger(pulsar.LoggerLevel.Warn),
)
consumer = client.subscribe(
    TOPIC,
    subscription_name=SUBSCRIPTION,
    consumer_type=pulsar.ConsumerType.Shared,
    negative_ack_redelivery_delay_ms=5000,
    dead_letter_policy=pulsar.ConsumerDeadLetterPolicy(
        max_redeliver_count=3,
        dead_letter_topic=DEAD_LETTER_TOPIC,
        initial_subscription_name="dlq-inspector",
    ),
    initial_position=pulsar.InitialPosition.Earliest,
)

print("waiting for messages, press Ctrl+C to stop")
start = time.time()
try:
    while True:
        msg = consumer.receive()
        text = msg.data().decode("utf-8")
        seconds = int(time.time() - start)
        if text.startswith("BAD"):
            print(f"[{seconds:>2}s] {text} | redelivery_count={msg.redelivery_count()} -> NACK")
            consumer.negative_acknowledge(msg)
        else:
            print(f"[{seconds:>2}s] {text} | redelivery_count={msg.redelivery_count()} -> ack")
            consumer.acknowledge(msg)
except KeyboardInterrupt:
    print("stopping")
finally:
    client.close()