
# ==========================================
# OS RESOURCE MANAGER SIMULATOR
# Programming Language: Python
# ==========================================


# ------------------------------------------
# PROCESSOR MANAGER
# ------------------------------------------

def processor_manager():

    while True:
        print("\n===================================")
        print("       PROCESSOR MANAGER")
        print("===================================")
        print("[1] FCFS Scheduling")
        print("[2] SJN Scheduling")
        print("[3] Priority Scheduling")
        print("[4] Round Robin")
        print("[0] Back to Main Menu")

        choice = input("\nChoose an algorithm: ").strip()

        if choice == "1":
            fcfs()

        elif choice == "2":
            sjn()

        elif choice == "3":
            priority_scheduling()

        elif choice == "4":
            round_robin()

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please try again.")


# ------------------------------------------
# INPUT PROCESS INFORMATION
# ------------------------------------------

def get_processes():

    processes = []

    while True:
        try:
            n = int(input("\nEnter number of processes: "))

            if n > 0:
                break

            print("Enter a number greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    for i in range(n):

        print(f"\nProcess {i + 1}")

        while True:
            pid = input("Process ID: ").strip()

            if not pid:
                print("Process ID cannot be empty.")

            elif any(p["pid"] == pid for p in processes):
                print("Process ID already exists.")

            else:
                break

        while True:
            try:
                arrival = int(input("Arrival Time: "))

                if arrival >= 0:
                    break

                print("Arrival time cannot be negative.")

            except ValueError:
                print("Enter a valid whole number.")

        while True:
            try:
                burst = int(input("Burst Time: "))

                if burst > 0:
                    break

                print("Burst time must be greater than zero.")

            except ValueError:
                print("Enter a valid whole number.")

        while True:
            try:
                priority = int(input("Priority: "))

                if priority >= 0:
                    break

                print("Priority cannot be negative.")

            except ValueError:
                print("Enter a valid whole number.")

        processes.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "priority": priority
        })

    return processes


# ------------------------------------------
# DISPLAY SCHEDULING RESULTS
# ------------------------------------------

def display_results(processes, gantt):

    total_waiting = 0
    total_turnaround = 0

    print("\n========== GANTT CHART ==========")

    for item in gantt:
        pid, start, end = item
        print(f"| {pid} ({start}-{end}) ", end="")

    print("|")

    print("\n========== PROCESS RESULTS ==========")

    print("PID\tAT\tBT\tCT\tTAT\tWT")

    for p in processes:

        print(
            f"{p['pid']}\t"
            f"{p['arrival']}\t"
            f"{p['burst']}\t"
            f"{p['completion']}\t"
            f"{p['turnaround']}\t"
            f"{p['waiting']}"
        )

        total_waiting += p["waiting"]
        total_turnaround += p["turnaround"]

    n = len(processes)

    print("\n========== AVERAGE RESULTS ==========")

    print(f"Average Waiting Time: {total_waiting / n:.2f}")

    print(f"Average Turnaround Time: {total_turnaround / n:.2f}")


# ------------------------------------------
# FCFS SCHEDULING
# ------------------------------------------

def fcfs():

    print("\n========== FCFS SCHEDULING ==========")

    processes = get_processes()

    # Sort processes by arrival time
    processes.sort(key=lambda p: p["arrival"])

    current_time = 0
    gantt = []

    for p in processes:

        # Check if CPU is idle
        if current_time < p["arrival"]:

            gantt.append(("Idle", current_time, p["arrival"]))

            current_time = p["arrival"]

        start = current_time

        current_time += p["burst"]

        completion = current_time

        turnaround = completion - p["arrival"]

        waiting = turnaround - p["burst"]

        p["completion"] = completion
        p["turnaround"] = turnaround
        p["waiting"] = waiting

        gantt.append((p["pid"], start, completion))

    display_results(processes, gantt)


# ------------------------------------------
# SJN SCHEDULING (NON-PREEMPTIVE)
# ------------------------------------------

def sjn():

    print("\n========== SJN SCHEDULING ==========")

    processes = get_processes()

    current_time = 0
    completed = 0
    n = len(processes)

    gantt = []

    while completed < n:

        # Find processes that have arrived
        available = [
            p for p in processes
            if p["arrival"] <= current_time
            and "completion" not in p
        ]

        # If no process is available, CPU waits
        if not available:

            next_arrival = min(
                p["arrival"]
                for p in processes
                if "completion" not in p
            )

            gantt.append(("Idle", current_time, next_arrival))

            current_time = next_arrival

            continue

        # Select the process with the shortest burst time
        selected = min(
            available,
            key=lambda p: (p["burst"], p["arrival"])
        )

        start = current_time

        current_time += selected["burst"]

        completion = current_time

        turnaround = completion - selected["arrival"]

        waiting = turnaround - selected["burst"]

        selected["completion"] = completion
        selected["turnaround"] = turnaround
        selected["waiting"] = waiting

        gantt.append((selected["pid"], start, completion))

        completed += 1

    display_results(processes, gantt)

def priority_scheduling():
    print("\n=== PRIORITY SCHEDULING (NON-PREEMPTIVE) ===")
    print("Note: Lower priority number = Higher priority (e.g., 1 is highest)")

    processes = []
    while True:
        try:
            n = int(input("Enter number of processes: "))
            if n > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Enter an integer.")

    for i in range(n):
        print(f"\nProcess P{i+1}:")
        while True:
            try:
                arrival = int(input("  Arrival Time: "))
                burst = int(input("  Burst Time: "))
                priority = int(input("  Priority: "))
                if arrival >= 0 and burst > 0 and priority >= 0:
                    processes.append({
                        "pid": f"P{i+1}",
                        "arrival": arrival,
                        "burst": burst,
                        "priority": priority,
                        "completion": 0,
                        "turnaround": 0,
                        "waiting": 0,
                        "completed": False
                    })
                    break
                print("  Arrival/Priority must be >= 0 and Burst > 0.")
            except ValueError:
                print("  Invalid input. Enter integers only.")

    current_time = 0
    completed = 0
    gantt = []

    while completed < n:
        available = [p for p in processes if p["arrival"] <= current_time and not p["completed"]]
        if not available:
            current_time += 1
            continue

        # Select process with lowest priority number (highest priority), tie-break by arrival time
        highest = min(available, key=lambda x: (x["priority"], x["arrival"]))

        start_time = current_time
        current_time += highest["burst"]
        highest["completion"] = current_time
        highest["turnaround"] = highest["completion"] - highest["arrival"]
        highest["waiting"] = highest["turnaround"] - highest["burst"]
        highest["completed"] = True

        gantt.append((highest["pid"], start_time, current_time))
        completed += 1

    display_results(processes, gantt)

def round_robin():
    print("\n=== ROUND ROBIN SCHEDULING ===")

    processes = []
    while True:
        try:
            n = int(input("Enter number of processes: "))
            if n > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Enter an integer.")

    for i in range(n):
        print(f"\nProcess P{i+1}:")
        while True:
            try:
                arrival = int(input("  Arrival Time: "))
                burst = int(input("  Burst Time: "))
                if arrival >= 0 and burst > 0:
                    processes.append({
                        "pid": f"P{i+1}",
                        "arrival": arrival,
                        "burst": burst,
                        "remaining": burst,
                        "completion": 0,
                        "turnaround": 0,
                        "waiting": 0
                    })
                    break
                print("  Arrival must be >= 0 and Burst > 0.")
            except ValueError:
                print("  Invalid input. Enter integers only.")

    while True:
        try:
            quantum = int(input("\nEnter Time Quantum: "))
            if quantum > 0:
                break
            print("Time Quantum must be greater than 0.")
        except ValueError:
            print("Invalid input. Enter an integer.")

    current_time = 0
    completed = 0
    gantt = []
    queue = []
    visited = [False] * n

    sorted_indices = sorted(range(n), key=lambda idx: processes[idx]["arrival"])

    for idx in sorted_indices:
        if processes[idx]["arrival"] <= current_time:
            queue.append(idx)
            visited[idx] = True

    while completed < n:
        if not queue:
            current_time += 1
            for idx in sorted_indices:
                if not visited[idx] and processes[idx]["arrival"] <= current_time:
                    queue.append(idx)
                    visited[idx] = True
            continue

        idx = queue.pop(0)
        proc = processes[idx]

        exec_time = min(quantum, proc["remaining"])
        start_time = current_time
        current_time += exec_time
        proc["remaining"] -= exec_time
        gantt.append((proc["pid"], start_time, current_time))

        for next_idx in sorted_indices:
            if not visited[next_idx] and processes[next_idx]["arrival"] <= current_time:
                queue.append(next_idx)
                visited[next_idx] = True

        if proc["remaining"] > 0:
            queue.append(idx)
        else:
            proc["completion"] = current_time
            proc["turnaround"] = proc["completion"] - proc["arrival"]
            proc["waiting"] = proc["turnaround"] - proc["burst"]
            completed += 1

    display_results(processes, gantt)
# ------------------------------------------
# MEMORY MANAGER
# ------------------------------------------

def memory_manager():

    while True:
        print("\n========= MEMORY MANAGER =========")
        print("[1] First-Fit Allocation")
        print("[2] Best-Fit Allocation")
        print("[3] Worst-Fit Allocation")
        print("[0] Back to Main Menu")
        print("==================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            first_fit()
        elif choice == "2":
            best_fit()
        elif choice == "3":
            worst_fit()
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")


def get_memory_inputs():
    num_blocks = int(input("\nEnter number of memory blocks: "))
    blocks = []
    for i in range(num_blocks):
        size = int(input(f"Enter size of Block {i + 1}: "))
        blocks.append(size)

    num_processes = int(input("\nEnter number of processes: "))
    processes = []
    for i in range(num_processes):
        size = int(input(f"Enter memory needed for P{i + 1}: "))
        processes.append(size)

    return blocks, processes


def display_memory_results(algorithm_name, processes, allocation, remaining_blocks):
    print(f"\n========== {algorithm_name} RESULTS ==========")
    print("Process\t\tSize\t\tBlock Allocated")

    for i in range(len(processes)):
        if allocation[i] != -1:
            print(f"P{i + 1}\t\t{processes[i]}\t\tBlock {allocation[i] + 1}")
        else:
            print(f"P{i + 1}\t\t{processes[i]}\t\tNot Allocated")

    print("\n========== REMAINING BLOCK SIZES ==========")
    for i in range(len(remaining_blocks)):
        print(f"Block {i + 1}: {remaining_blocks[i]}")
    print("===========================================")


def first_fit():
    print("\n--- First-Fit Memory Allocation ---")
    blocks, processes = get_memory_inputs()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        for j in range(len(blocks)):
            if blocks[j] >= processes[i]:
                allocation[i] = j
                blocks[j] -= processes[i]
                break

    display_memory_results("FIRST-FIT ALLOCATION", processes, allocation, blocks)


def best_fit():
    print("\n--- Best-Fit Memory Allocation ---")
    blocks, processes = get_memory_inputs()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        best_idx = -1
        for j in range(len(blocks)):
            if blocks[j] >= processes[i]:
                if best_idx == -1 or blocks[j] < blocks[best_idx]:
                    best_idx = j

        if best_idx != -1:
            allocation[i] = best_idx
            blocks[best_idx] -= processes[i]

    display_memory_results("BEST-FIT ALLOCATION", processes, allocation, blocks)


def worst_fit():
    print("\n--- Worst-Fit Memory Allocation ---")
    blocks, processes = get_memory_inputs()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        worst_idx = -1
        for j in range(len(blocks)):
            if blocks[j] >= processes[i]:
                if worst_idx == -1 or blocks[j] > blocks[worst_idx]:
                    worst_idx = j

        if worst_idx != -1:
            allocation[i] = worst_idx
            blocks[worst_idx] -= processes[i]

    display_memory_results("WORST-FIT ALLOCATION", processes, allocation, blocks)


# ------------------------------------------
# DEVICE MANAGER (DISK SCHEDULING)
# ------------------------------------------

def device_manager():

    while True:
        print("\n========= DEVICE MANAGER =========")
        print("[1] FCFS Disk Scheduling")
        print("[2] SSTF Disk Scheduling")
        print("[3] SCAN Disk Scheduling")
        print("[4] C-SCAN Disk Scheduling")
        print("[0] Back to Main Menu")
        print("==================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            disk_fcfs()
        elif choice == "2":
            disk_sstf()
        elif choice == "3":
            disk_scan()
        elif choice == "4":
            disk_cscan()
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")


def get_disk_inputs():
    n = int(input("\nEnter number of disk requests: "))
    requests = []
    for i in range(n):
        track = int(input(f"Enter track request {i + 1}: "))
        requests.append(track)
    head = int(input("Enter initial head position: "))
    return requests, head


def display_disk_results(algorithm_name, head, sequence, total_movement):
    print(f"\n========== {algorithm_name} RESULTS ==========")
    full_path = [str(head)] + [str(track) for track in sequence]
    print("Seek Sequence:", " -> ".join(full_path))
    print(f"Total Head Movement: {total_movement} cylinders")
    print(f"Average Seek Length: {total_movement / len(sequence):.2f} cylinders")
    print("===========================================")


def disk_fcfs():
    print("\n--- FCFS Disk Scheduling ---")
    requests, head = get_disk_inputs()

    current = head
    total_movement = 0
    for track in requests:
        total_movement += abs(track - current)
        current = track

    display_disk_results("FCFS DISK SCHEDULING", head, requests, total_movement)


def disk_sstf():
    print("\n--- SSTF Disk Scheduling ---")
    requests, head = get_disk_inputs()

    pending = requests.copy()
    current = head
    sequence = []
    total_movement = 0

    while pending:
        closest = min(pending, key=lambda track: abs(track - current))
        total_movement += abs(closest - current)
        current = closest
        sequence.append(closest)
        pending.remove(closest)

    display_disk_results("SSTF DISK SCHEDULING", head, sequence, total_movement)


def disk_scan():
    print("\n--- SCAN (Elevator) Disk Scheduling ---")
    requests, head = get_disk_inputs()
    disk_size = int(input("Enter total disk size (number of cylinders, e.g., 200): "))
    direction = input("Enter initial head direction (left/right): ").strip().lower()

    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])

    sequence = []
    if direction == "left":
        sequence.extend(reversed(left))
        if right:
            sequence.append(0)
            sequence.extend(right)
    else:
        sequence.extend(right)
        if left:
            sequence.append(disk_size - 1)
            sequence.extend(reversed(left))

    current = head
    total_movement = 0
    for track in sequence:
        total_movement += abs(track - current)
        current = track

    display_disk_results(f"SCAN ({direction.upper()}) DISK SCHEDULING", head, sequence, total_movement)


def disk_cscan():
    print("\n--- C-SCAN (Circular SCAN) Disk Scheduling ---")
    requests, head = get_disk_inputs()
    disk_size = int(input("Enter total disk size (number of cylinders, e.g., 200): "))
    direction = input("Enter sweep direction (right/left): ").strip().lower()

    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])

    sequence = []
    if direction == "left":
        sequence.extend(reversed(left))
        if right:
            sequence.append(0)
            sequence.append(disk_size - 1)
            sequence.extend(reversed(right))
    else:
        sequence.extend(right)
        if left:
            sequence.append(disk_size - 1)
            sequence.append(0)
            sequence.extend(left)

    current = head
    total_movement = 0
    for track in sequence:
        total_movement += abs(track - current)
        current = track

    display_disk_results(f"C-SCAN ({direction.upper()}) DISK SCHEDULING", head, sequence, total_movement)


# ------------------------------------------
# FILE MANAGER AND SECURITY
# ------------------------------------------

def file_manager():
    total_blocks = 16
    disk_blocks = [None] * total_blocks
    files = {}
    current_user = "admin"

    while True:
        print("\n========= FILE MANAGER & SECURITY =========")
        print(f"Active User: [{current_user.upper()}]")
        print("[1] Create & Allocate File")
        print("[2] View Directory & Disk Blocks")
        print("[3] Access File (Read / Write / Execute)")
        print("[4] Change File Permissions (chmod)")
        print("[5] Switch User (Admin / Guest)")
        print("[6] Delete File")
        print("[0] Back to Main Menu")
        print("===========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("\nEnter file name (e.g., report.txt): ").strip()
            if name in files:
                print(f"Error: File '{name}' already exists.")
                continue

            size = int(input(f"Enter file size in blocks (1-{total_blocks}): "))
            if size <= 0 or size > total_blocks:
                print("Invalid file size.")
                continue

            print("Allocation Method: [1] Contiguous  [2] Linked  [3] Indexed")
            method_choice = input("Choose method (1-3): ").strip()
            perms = input("Enter guest permissions (e.g., r--, rw-, rwx, ---): ").strip().lower()

            free_indices = [i for i, b in enumerate(disk_blocks) if b is None]
            allocated = []
            method_name = ""

            if method_choice == "1":
                method_name = "Contiguous"
                for start in range(total_blocks - size + 1):
                    if all(disk_blocks[start + j] is None for j in range(size)):
                        allocated = list(range(start, start + size))
                        break
                if not allocated:
                    print("Allocation Failed: Not enough contiguous free blocks.")
                    continue

            elif method_choice == "2":
                method_name = "Linked"
                if len(free_indices) < size:
                    print("Allocation Failed: Not enough free blocks.")
                    continue
                allocated = free_indices[:size]

            elif method_choice == "3":
                method_name = "Indexed"
                if len(free_indices) < size + 1:
                    print("Allocation Failed: Need 1 extra block for index block.")
                    continue
                allocated = free_indices[:size + 1]

            else:
                print("Invalid allocation method.")
                continue

            for idx in allocated:
                disk_blocks[idx] = name

            files[name] = {
                "owner": current_user,
                "method": method_name,
                "blocks": allocated,
                "guest_perms": perms
            }
            print(f"Success: '{name}' allocated using {method_name} -> Blocks {allocated}")

        elif choice == "2":
            print("\n---------- DIRECTORY TABLE ----------")
            if not files:
                print("Directory is empty.")
            else:
                print(f"{'File Name':<15} {'Method':<12} {'Guest Perms':<12} {'Allocated Blocks'}")
                for fname, info in files.items():
                    if info["method"] == "Linked":
                        blk_str = " -> ".join(map(str, info["blocks"])) + " -> NULL"
                    elif info["method"] == "Indexed":
                        blk_str = f"Index[{info['blocks'][0]}] -> {info['blocks'][1:]}"
                    else:
                        blk_str = str(info["blocks"])
                    print(f"{fname:<15} {info['method']:<12} {info['guest_perms']:<12} {blk_str}")

            print("\n---------- DISK BLOCK MAP (0-15) ----------")
            for i in range(0, total_blocks, 4):
                row = [f"[{j}: {disk_blocks[j] if disk_blocks[j] else 'FREE'}]" for j in range(i, i + 4)]
                print("  ".join(f"{item:<18}" for item in row))
            print("-------------------------------------------")

        elif choice == "3":
            name = input("\nEnter file name to access: ").strip()
            if name not in files:
                print("Error: File not found.")
                continue

            op = input("Operation ([r] Read / [w] Write / [x] Execute): ").strip().lower()
            if op not in ("r", "w", "x"):
                print("Invalid operation.")
                continue

            if current_user == "admin":
                print(f"ACCESS GRANTED: Admin has full privileges to '{name}' ({op.upper()}).")
            else:
                if op in files[name]["guest_perms"]:
                    print(f"ACCESS GRANTED: Guest permitted to perform '{op.upper()}' on '{name}'.")
                else:
                    print(f"ACCESS DENIED: Guest lacks '{op.upper()}' permission on '{name}' (Perms: {files[name]['guest_perms']}).")

        elif choice == "4":
            if current_user != "admin":
                print("SECURITY ERROR: Only Admin can modify file permissions.")
                continue
            name = input("\nEnter file name: ").strip()
            if name not in files:
                print("Error: File not found.")
                continue
            new_perms = input("Enter new guest permissions (e.g., r--, rw-, rwx, ---): ").strip().lower()
            files[name]["guest_perms"] = new_perms
            print(f"Permissions for '{name}' updated to '{new_perms}'.")

        elif choice == "5":
            current_user = "guest" if current_user == "admin" else "admin"
            print(f"\nSwitched active user to: {current_user.upper()}")

        elif choice == "6":
            name = input("\nEnter file name to delete: ").strip()
            if name not in files:
                print("Error: File not found.")
                continue
            for idx in files[name]["blocks"]:
                disk_blocks[idx] = None
            del files[name]
            print(f"Deleted '{name}' and freed its disk blocks.")

        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")


# ------------------------------------------
# DEADLOCK MANAGER (BANKER'S ALGORITHM)
# ------------------------------------------

def deadlock_manager():
    while True:
        print("\n========= DEADLOCK MANAGER (BANKER'S ALGORITHM) =========")
        print("[1] Run Banker's Algorithm (Custom Input)")
        print("[2] Run Banker's Algorithm (Quick Preset Demo)")
        print("[0] Back to Main Menu")
        print("=========================================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            n = int(input("\nEnter number of processes (e.g., 5): "))
            m = int(input("Enter number of resource types (e.g., 3): "))

            print("\nEnter Allocation Matrix (space-separated values per process):")
            allocation = []
            for i in range(n):
                row = list(map(int, input(f"  P{i} Allocation: ").split()))
                allocation.append(row)

            print("\nEnter Max Demand Matrix (space-separated values per process):")
            max_demand = []
            for i in range(n):
                row = list(map(int, input(f"  P{i} Max: ").split()))
                max_demand.append(row)

            available = list(map(int, input("\nEnter Available Resources (space-separated): ").split()))
            run_bankers_algorithm(n, m, allocation, max_demand, available)

        elif choice == "2":
            print("\n--- Loading Standard 5-Process, 3-Resource Preset ---")
            n, m = 5, 3
            allocation = [
                [0, 1, 0],  # P0
                [2, 0, 0],  # P1
                [3, 0, 2],  # P2
                [2, 1, 1],  # P3
                [0, 0, 2],  # P4
            ]
            max_demand = [
                [7, 5, 3],  # P0
                [3, 2, 2],  # P1
                [9, 0, 2],  # P2
                [2, 2, 2],  # P3
                [4, 3, 3],  # P4
            ]
            available = [3, 3, 2]
            run_bankers_algorithm(n, m, allocation, max_demand, available)

        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")


def run_bankers_algorithm(n, m, allocation, max_demand, available):
    need = [[max_demand[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    print("\n---------------- RESOURCE ALLOCATION TABLE ----------------")
    print(f"{'Process':<10} {'Allocation':<15} {'Max':<15} {'Need'}")
    for i in range(n):
        print(f"P{i:<9} {str(allocation[i]):<15} {str(max_demand[i]):<15} {str(need[i])}")
    print(f"\nAvailable Resources: {available}")
    print("-----------------------------------------------------------")

    is_safe, safe_seq = check_safety(n, m, allocation, need, available)

    if is_safe:
        seq_str = " -> ".join(f"P{p}" for p in safe_seq)
        print(f"RESULT: SYSTEM IS IN A SAFE STATE!")
        print(f"Safe Execution Sequence: {seq_str}")
    else:
        print("RESULT: SYSTEM IS IN AN UNSAFE STATE! (Potential Deadlock)")
        return

    req_choice = input("\nSimulate a new resource request? (y/n): ").strip().lower()
    if req_choice == "y":
        pid = int(input(f"Enter requesting Process ID (0 to {n - 1}): "))
        request = list(map(int, input(f"Enter request vector for P{pid} ({m} values, e.g., 1 0 2): ").split()))

        if any(request[j] > need[pid][j] for j in range(m)):
            print(f"ERROR: Request {request} exceeds P{pid}'s declared maximum need {need[pid]}.")
            return
        if any(request[j] > available[j] for j in range(m)):
            print(f"WAIT: Resources not available right now (Available: {available}). P{pid} must wait.")
            return

        # Tentatively allocate resources
        new_avail = [available[j] - request[j] for j in range(m)]
        new_alloc = [row[:] for row in allocation]
        new_need = [row[:] for row in need]
        for j in range(m):
            new_alloc[pid][j] += request[j]
            new_need[pid][j] -= request[j]

        safe_after, new_seq = check_safety(n, m, new_alloc, new_need, new_avail)
        if safe_after:
            seq_str = " -> ".join(f"P{p}" for p in new_seq)
            print(f"REQUEST GRANTED: System remains in a SAFE STATE.")
            print(f"New Safe Sequence: {seq_str}")
        else:
            print(f"REQUEST DENIED: Granting {request} to P{pid} leads to an UNSAFE STATE (Deadlock Risk)!")


def check_safety(n, m, allocation, need, available):
    work = available[:]
    finish = [False] * n
    safe_seq = []

    while len(safe_seq) < n:
        progressed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allocation[i][j]
                finish[i] = True
                safe_seq.append(i)
                progressed = True
        if not progressed:
            return False, []

    return True, safe_seq

# ------------------------------------------
# MAIN MENU
# ------------------------------------------

def main():

    while True:

        print("\n===================================")
        print("       OS RESOURCE MANAGER")
        print("===================================")

        print("[1] Processor Manager")
        print("[2] Memory Manager")
        print("[3] Device Manager")
        print("[4] File Manager and Security")
        print("[5] Deadlock Manager")
        print("[0] Exit")

        print("===================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            processor_manager()

        elif choice == "2":
            memory_manager()

        elif choice == "3":
            device_manager()

        elif choice == "4":
            file_manager()

        elif choice == "5":
            deadlock_manager()

        elif choice == "0":
            print("\nThank you for using OS Resource Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


# ------------------------------------------
# START PROGRAM
# ------------------------------------------

if __name__ == "__main__":
    main()
