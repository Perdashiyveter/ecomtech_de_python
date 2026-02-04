from clickhouse_driver import Client
import config


def get_client():
    return Client(
        host=config.CLICKHOUSE_HOST,
        port=config.CLICKHOUSE_PORT,
        user=config.CLICKHOUSE_USER,
        password=config.CLICKHOUSE_PASSWORD,
        database=config.CLICKHOUSE_DATABASE
    )


CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS events_table
(
    date Date,
    event_time DateTime,
    event LowCardinality(String),
    device_id UUID,
    city LowCardinality(String),
    device_os LowCardinality(String)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(date)
ORDER BY (date, event, city, device_id);
"""

if __name__ == "__main__":
    client = get_client()
    result = client.execute(CREATE_TABLE_SQL)
    print(result)