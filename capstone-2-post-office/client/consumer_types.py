import sys

import pulsar

SERVICE_URL = "pulsar://localhost:16650"
TOPIC = "persistent://lithium/month-end/type-test"

CONSUMER_TYPES = {
    "exclusive": pulsar.ConsumerType.Exclusive,
    "failover": pulsar.ConsumerType.Failover,
    "shared": pulsar.ConsumerType.Shared,
    "key_shared": pulsar.ConsumerType.KeyShared,
}

type_name = sys.argv[1]
consumer_name = sys.argv[2]
subscription = "sub-" + type_name

client = pulsar.Client(
    SERVICE_URL,
    logger=pulsar.ConsoleLogger(pulsar.LoggerLevel.Warn),
)
consumer = client.subscribe(
    TOPIC,
    subscription_name=subscription,
    consumer_type=CONSUMER_TYPES[type_name],
    consumer_name=consumer_name,
    initial_position=pulsar.InitialPosition.Earliest,
)

print(f"[{consumer_name}] subscribed to {subscription} as {type_name}")
try:
    while True:
        msg = consumer.receive()
        print(f"[{consumer_name}] key={msg.partition_key()} | {msg.data().decode('utf-8')}")
        consumer.acknowledge(msg)
except KeyboardInterrupt:
    print(f"[{consumer_name}] stopping")
finally:
    client.close()