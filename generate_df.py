import pandas as pd
import numpy as np
import uuid
from datetime import datetime, timedelta


def generate_df(rows: int) -> pd.DataFrame:
    np.random.seed(1)

    start_date = datetime(2025, 1, 1)
    end_date = datetime(2025, 12, 31)
    days_range = (end_date - start_date).days+1

    events = ["view", 'purchase', 'add_to_cart']
    cities = ["Москва", "Новосибирск", "Тула", "Казань", "Санкт-Петербург", "Саратов"]
    devices = ["Android", "iOS"]

    random_days = np.random.randint(0, days_range, size=rows)
    dates = [start_date + timedelta(days=int(d)) for d in random_days]

    random_seconds = np.random.randint(0, 24*60*60, size=rows)
    event_times = [
        d + timedelta(seconds=int(s)) for d,s in zip(dates, random_seconds)
    ]

    df = pd.DataFrame({
        "date": [d.date() for d in dates],
        "event_time": event_times,
        "event": np.random.choice(events, size=rows),
        "device_id": [str(uuid.uuid4()) for _ in range(rows)],
        "city": np.random.choice(cities, size=rows),
        "device_os": np.random.choice(devices, size=rows)
    })

    return df