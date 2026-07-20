from collections import deque

processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 1, "burst": 3},
    {"id": "P3", "arrival": 2, "burst": 8},
    {"id": "P4", "arrival": 3, "burst": 6},
    {"id": "P5", "arrival": 4, "burst": 2}
]


def print_results(name, results):
    print(f"\n{name}")
    print("-" * 50)
    print("Process\tWaiting\tTurnaround")

    total_wait = 0
    total_turn = 0

    for r in results:
        print(f"{r['id']}\t{r['waiting']}\t{r['turnaround']}")
        total_wait += r["waiting"]
        total_turn += r["turnaround"]

    print("\nAverage Waiting Time:", round(total_wait / len(results), 2))
    print("Average Turnaround Time:", round(total_turn / len(results), 2))


def fcfs(processes):
    time = 0
    results = []

    for p in sorted(processes, key=lambda x: x["arrival"]):
        if time < p["arrival"]:
            time = p["arrival"]

        waiting = time - p["arrival"]
        turnaround = waiting + p["burst"]
        time += p["burst"]

        results.append({
            "id": p["id"],
            "waiting": waiting,
            "turnaround": turnaround
        })

    return results


def sjf(processes):
    processes = sorted(processes, key=lambda x: x["arrival"])
    completed = []
    ready = []
    time = 0
    index = 0

    while len(completed) < len(processes):

        while index < len(processes) and processes[index]["arrival"] <= time:
            ready.append(processes[index])
            index += 1

        if not ready:
            time += 1
            continue

        ready.sort(key=lambda x: (x["burst"], x["arrival"]))

        p = ready.pop(0)

        waiting = time - p["arrival"]
        turnaround = waiting + p["burst"]

        completed.append({
            "id": p["id"],
            "waiting": waiting,
            "turnaround": turnaround
        })

        time += p["burst"]

    return completed


def round_robin(processes, quantum):
    proc = []

    for p in processes:
        proc.append({
            "id": p["id"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "remaining": p["burst"]
        })

    proc.sort(key=lambda x: x["arrival"])

    queue = deque()
    time = 0
    index = 0
    completed = []

    while queue or index < len(proc):

        while index < len(proc) and proc[index]["arrival"] <= time:
            queue.append(proc[index])
            index += 1

        if not queue:
            time += 1
            continue

        current = queue.popleft()

        execute = min(quantum, current["remaining"])
        current["remaining"] -= execute
        time += execute

        while index < len(proc) and proc[index]["arrival"] <= time:
            queue.append(proc[index])
            index += 1

        if current["remaining"] > 0:
            queue.append(current)
        else:
            turnaround = time - current["arrival"]
            waiting = turnaround - current["burst"]

            completed.append({
                "id": current["id"],
                "waiting": waiting,
                "turnaround": turnaround
            })

    return completed
  
print_results("FCFS", fcfs(processes))
print_results("SJF", sjf(processes))
print_results("Round Robin (Quantum = 2)", round_robin(processes, 2))
