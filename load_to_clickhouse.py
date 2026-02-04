from clickhouse_client import get_client
from generate_df import generate_df
import config
from tqdm import tqdm # длч красоты

INSERT_SQL = f"""
INSERT INTO {config.TABLE_NAME}
(date, event_time, event, device_id, city, device_os)
VALUES
"""


def load_data():
    client = get_client()

    rows = config.ROWS // config.ROWS_TO_LOAD

    for _ in tqdm(range(rows)):
        df = generate_df(config.ROWS_TO_LOAD)

        data = list(df.itertuples(index=False, name=None))
        client.execute(INSERT_SQL, data)


if __name__ == "__main__":
    load_data()
