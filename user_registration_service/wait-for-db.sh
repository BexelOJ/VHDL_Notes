#!/bin/bash
set -e

HOST="$1"
shift
CMD="$@"

if [ -z "$HOST" ]; then
  echo "Usage: $0 <mysql-host> <command>"
  exit 1
fi

echo "Waiting for MySQL at $HOST..."

MAX_RETRIES=30
SLEEP_TIME=2
COUNTER=0

until mysql -h "$HOST" -u "$MYSQL_USER" -p"$MYSQL_PASSWORD" --ssl=FALSE -e "SELECT 1;" >/dev/null 2>&1; do
    COUNTER=$((COUNTER+1))
    if [ $COUNTER -ge $MAX_RETRIES ]; then
        echo "MySQL at $HOST is still unavailable after $MAX_RETRIES attempts, exiting."
        exit 1
    fi
    echo "MySQL not ready yet… sleeping $SLEEP_TIME seconds"
    sleep $SLEEP_TIME
done

echo "MySQL is up — executing command"
exec $CMD
