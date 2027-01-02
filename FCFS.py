processes = [
    # name, arrival, burst, priority
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]


def display(title, completion):
    print(f"\n--- {title} ---")
    print("Process  AT  BT  CT  TAT  WT")

    total_tat = 0
    total_wt = 0

    for name, at, bt, priority in processes:
        ct = completion[name]
        tat = ct - at       # turnaround time
        wt = tat - bt       # waiting time
        total_tat += tat
        total_wt += wt
        print(f"{name:<7}{at:>4}{bt:>4}{ct:>4}{tat:>5}{wt:>4}")

    n = len(processes)
    print(f"Average Turnaround Time: {total_tat / n:.2f}")
    print(f"Average Waiting Time: {total_wt / n:.2f}")


# 1. First-Come, First-Served
def fcfs():
    time = 0
    completion = {}

    pending = sorted(processes, key=lambda p: p[1])

    for p in pending:
        time = max(time, p[1])
        time = time + p[2]
        completion[p[0]] = time

    display("FCFS", completion)


fcfs()   # this line runs the function