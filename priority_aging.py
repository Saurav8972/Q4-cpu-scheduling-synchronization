processes = [
    {"id": "P1", "priority": 5},
    {"id": "P2", "priority": 2},
    {"id": "P3", "priority": 8},
    {"id": "P4", "priority": 3},
    {"id": "P5", "priority": 1}
]

print("Priority Scheduling with Aging")
print("-" * 45)
print("Higher number = Higher priority\n")

print("Initial Priorities")
for p in processes:
    print(p["id"], "Priority =", p["priority"])

print("\nAssume new high-priority processes continue to arrive.")
print("Without aging, P5 would keep waiting (starvation).\n")

print("Aging Process")
print("Step\tP5 Priority")

wait_priority = 1

for step in range(1, 4):
    wait_priority += 2
    print(step, "\t", wait_priority)

print("\nFinal Priorities")

processes[-1]["priority"] = wait_priority

for p in processes:
    print(p["id"], "Priority =", p["priority"])

print("\nAfter aging, P5 gets a higher priority and can be scheduled.")
