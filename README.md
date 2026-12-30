# Capstone 2: Run the Post Office

A Docker Compose setup that runs a single Apache Pulsar standalone broker on non-default ports.

## The lab

| Item | Value |
| --- | --- |
| Image and version | `apachepulsar/pulsar:4.2.0` |
| Container name | `pulsar-capstone2` |
| Client address | `pulsar://localhost:16650` |
| Admin address | `http://localhost:18080` |
| Volume name | `pulsar-data` (Compose prefixes it with the project name, so Docker shows `capstone-2-post-office_pulsar-data`) |

## Run it

```bash
docker compose up -d
docker compose ps
```

`(healthy)` in the STATUS column means the healthcheck (`pulsar-admin brokers healthcheck`) passed, so the broker is ready to accept connections. It shows `(health: starting)` for the first 30 seconds or more.

## Check it

```bash
curl http://localhost:18080/admin/v2/brokers/health
curl http://localhost:18080/lookup/v2/topic/persistent/public/default/test
```

- The health call should print `ok`.
- The lookup call should print JSON that includes `"brokerUrl":"pulsar://localhost:16650"`, which shows the broker advertises the right address.

## Stop it

```bash
docker compose down      # stops and removes the container, keeps the data
docker compose down -v   # also deletes the volume, so all data is lost
```

The difference: `down` keeps the `pulsar-data` volume, so topics and messages survive the next `up`. `down -v` wipes it.

## What I learned

- I changed the ports to 16650 and 18080 so this lab does not clash with anything already using Pulsar's defaults (6650 and 8080).
- I set `advertisedAddress` to `localhost` because the broker tells clients which address to connect to. Without it, the broker may hand back an address that only works inside the container, and the lookup would send my client to the wrong place.
- A named volume keeps the data when the container is removed, and only `down -v` deletes it.
