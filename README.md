# CPU Scheduling Simulation, Synchronization and Deadlock Analysis

## 1. Priority Scheduling with Aging

The scheduling uses the convention that a higher numeric value means a higher scheduling priority.

### Initial Priorities

| Process | Priority |
|---------|---------:|
| P1 | 5 |
| P2 | 2 |
| P3 | 8 |
| P4 | 3 |
| P5 | 1 |

New high-priority processes are assumed to continue arriving. Without aging, **P5** would keep waiting and suffer starvation.

### Aging Trace

| Step | P5 Priority |
|------|------------:|
| Initial | 1 |
| Step 1 | 3 |
| Step 2 | 5 |
| Step 3 | 7 |

After aging, P5 receives a higher priority and is eventually scheduled.

---

## 2. Deadlock Analysis

### Scenario

Three backend processes (P1, P2, and P3) require three resources:

- R1 – Database Connection
- R2 – File Lock
- R3 – Cache Lock

### Four Necessary Conditions

- **Mutual Exclusion:** Only one process can use each resource at a time.
- **Hold and Wait:** Each process holds one resource while waiting for another.
- **No Preemption:** Resources cannot be taken away until released voluntarily.
- **Circular Wait:** P1 waits for P2, P2 waits for P3, and P3 waits for P1.

### Resource Allocation Graph

```text
R1 -> P1
P1 -> R2

R2 -> P2
P2 -> R3

R3 -> P3
P3 -> R1
```

### Edge to Remove

Removing the request **P3 → R1** breaks the circular wait and prevents the deadlock.

### Deadlock Prevention Strategy

**Resource Ordering**

All processes must request resources in the same fixed order (R1 → R2 → R3). This prevents circular wait.

**Limitation**

Processes may wait longer because resources must always be requested in the predefined order.
