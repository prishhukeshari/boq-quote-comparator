def within_rounding_tol(expected: float, actual: float, tol: float = 0.05) -> bool:
    return abs(float(actual) - float(expected)) <= float(tol)
