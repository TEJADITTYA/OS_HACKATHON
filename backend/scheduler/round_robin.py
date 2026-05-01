def run(processes, quantum=2):
    queue = sorted(processes, key=lambda x: x["arrival_time"])
    time = 0
    ready = []
    result = []
    remaining = {p["pid"]: p["burst_time"] for p in processes}

    while queue or ready:
        while queue and queue[0]["arrival_time"] <= time:
            ready.append(queue.pop(0))

        if not ready:
            time += 1
            continue

        current = ready.pop(0)
        pid = current["pid"]

        exec_time = min(quantum, remaining[pid])
        time += exec_time
        remaining[pid] -= exec_time

        if remaining[pid] == 0:
            completion = time
            result.append({
                **current,
                "completion_time": completion,
                "turnaround_time": completion - current["arrival_time"],
                "waiting_time": completion - current["arrival_time"] - current["burst_time"]
            })
        else:
            while queue and queue[0]["arrival_time"] <= time:
                ready.append(queue.pop(0))
            ready.append(current)

    return result