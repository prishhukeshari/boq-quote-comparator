def compute_send_schedule(batch_size: int = 6, interval_seconds: int = 180) -> list[int]:
    return [i * int(interval_seconds) for i in range(max(0, int(batch_size)))]
