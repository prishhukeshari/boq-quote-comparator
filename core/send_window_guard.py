def is_within_send_window(hour_24: int, start_hour: int = 9, end_hour: int = 17) -> bool:
    h = int(hour_24)
    return int(start_hour) <= h < int(end_hour)
