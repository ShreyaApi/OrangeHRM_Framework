import time


def measure_tat(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()

        assert (end - start) < 30, "TAT Breached"
        return result

    return wrapper
