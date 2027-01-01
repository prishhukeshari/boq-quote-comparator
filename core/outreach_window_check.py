def is_within_gulf_window(local_hour: int, start_hour: int = 9, end_hour: int = 17) -> bool:
    h = int(local_hour) % 24
    return int(start_hour) <= h < int(end_hour)
