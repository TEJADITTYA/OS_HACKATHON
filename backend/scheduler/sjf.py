def run(processes):
    time = 0
    completed = []
    processes = processes[:]

    while processes:
        available = [p for p in processes if p["arrival_time"] <= time]

        if not available:
            time += 1
            continue

        shortest = min(available, key=lambda x: x["burst_time"])
        processes.remove(shortest)

        start = time
        time += shortest["burst_time"]
        completion = time

        completed.append({
            **shortest,
            "start_time": start,
            "completion_time": completion,
            "turnaround_time": completion - shortest["arrival_time"],
            "waiting_time": start - shortest["arrival_time"]
        })

    return completed