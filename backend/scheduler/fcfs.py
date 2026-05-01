def run(processes):
    processes = sorted(processes, key=lambda x: x["arrival_time"])
    time = 0
    result = []

    for p in processes:
        if time < p["arrival_time"]:
            time = p["arrival_time"]

        start = time
        time += p["burst_time"]
        completion = time

        result.append({
            **p,
            "start_time": start,
            "completion_time": completion,
            "turnaround_time": completion - p["arrival_time"],
            "waiting_time": start - p["arrival_time"]
        })

    return result