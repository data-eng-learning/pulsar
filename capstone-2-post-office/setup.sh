#!/usr/bin/env bash
set -eu

CONTAINER=pulsar-capstone2
ADMIN_URL=http://localhost:18080

TENANT=lithium
NAMESPACE=month-end
TOPIC=calc-events

echo "Lab container : $CONTAINER"
echo "Admin URL     : $ADMIN_URL"
echo "Will create   : persistent://$TENANT/$NAMESPACE/$TOPIC"

padmin() {
  docker exec "$CONTAINER" bin/pulsar-admin --admin-url "$ADMIN_URL" "$@"
}

echo "Checking tenant $TENANT ..."
if padmin tenants list | grep -qx "$TENANT"; then
  echo "  already exists, skipping"
else
  padmin tenants create "$TENANT"
  echo "  created"
fi

echo "Checking namespace $TENANT/$NAMESPACE ..."
if padmin namespaces list "$TENANT" | grep -qx "$TENANT/$NAMESPACE"; then
  echo "  already exists, skipping"
else
  padmin namespaces create "$TENANT/$NAMESPACE"
  echo "  created"
fi

echo "Setting retention on $TENANT/$NAMESPACE (7 days, 1 GB) ..."
padmin namespaces set-retention "$TENANT/$NAMESPACE" --size 1G --time 7d

TOPIC_ADDRESS="persistent://$TENANT/$NAMESPACE/$TOPIC"
echo "Checking topic $TOPIC_ADDRESS ..."
if padmin topics list "$TENANT/$NAMESPACE" | grep -qx "$TOPIC_ADDRESS"; then
  echo "  already exists, skipping"
else
  padmin topics create "$TOPIC_ADDRESS"
  echo "  created"
fi

echo "Done."