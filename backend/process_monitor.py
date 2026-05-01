import random

def get_processes(n=5):
    processes = []
    for i in range(n):
        processes.append({
            "pid": i + 1,
            "arrival_time": random.randint(0, 5),
            "burst_time": random.randint(1, 10)
        })
    return processes