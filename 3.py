import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Time taken: {(end_time - start_time)* 1000} ms")
        return result
    return wrapper

@timer
def smth():
    time.sleep(0.5)
    return 1

print(smth())