def has_bid_quorum(bid_count: int, min_bidders: int = 3) -> bool:
    return int(bid_count) >= int(min_bidders)
