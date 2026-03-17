import tkinter as tk

# ================= DATA =================
board = [
    [5,3,0, 0,7,0, 0,0,0],
    [6,0,0, 1,9,5, 0,0,0],
    [0,9,8, 0,0,0, 0,6,0],

    [8,0,0, 0,6,0, 0,0,3],
    [4,0,0, 8,0,3, 0,0,1],
    [7,0,0, 0,2,0, 0,0,6],

    [0,6,0, 0,0,0, 2,8,0],
    [0,0,0, 4,1,9, 0,0,5],
    [0,0,0, 0,8,0, 0,7,9]
]

# ================= GLOBAL =================
steps = 0
MAX_STEPS = 50000   # 🔥 bisa dinaikkan kalau mau lebih aman
running = False

# ================= GUI =================
root = tk.Tk()
root.title("Sudoku Solver - Backtracking")

cells = []

# Grid
for i in range(9):
    row = []
    for j in range(9):
        e = tk.Entry(root, width=3, font=('Arial', 18), justify='center')
        e.grid(row=i, column=j, padx=2, pady=2)

        if board[i][j] != 0:
            e.insert(0, str(board[i][j]))
            e.config(state='disabled')

        row.append(e)
    cells.append(row)

# Label
label_title = tk.Label(root, text="Sudoku Backtracking Solver", font=("Arial", 14))
label_title.grid(row=9, column=0, columnspan=9)

label_steps = tk.Label(root, text="Steps: 0")
label_steps.grid(row=10, column=0, columnspan=9)

label_status = tk.Label(root, text="Status: Idle")
label_status.grid(row=11, column=0, columnspan=9)

# ================= FUNCTION =================
def update_gui():
    for i in range(9):
        for j in range(9):
            cells[i][j].config(state='normal')
            cells[i][j].delete(0, tk.END)

            if board[i][j] != 0:
                cells[i][j].insert(0, str(board[i][j]))
                cells[i][j].config(fg="blue")

            if (i, j) in original_cells:
                cells[i][j].config(state='disabled')
            else:
                cells[i][j].config(state='readonly')

    root.update()

def find_empty():
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None

def is_safe(num, row, col):
    if num in board[row]:
        return False

    for i in range(9):
        if board[i][col] == num:
            return False

    start_row, start_col = row - row % 3, col - col % 3
    for i in range(3):
        for j in range(3):
            if board[start_row+i][start_col+j] == num:
                return False

    return True

def solve():
    global steps, running

    if not running:
        label_status.config(text="⛔ Dihentikan manual")
        return False

    steps += 1
    label_steps.config(text=f"Steps: {steps}")

    # 🔴 LIMIT
    if steps > MAX_STEPS:
        label_status.config(text="❌ Dihentikan (limit tercapai)")
        return False

    find = find_empty()
    if not find:
        label_status.config(text="✅ Solusi ditemukan")
        return True

    row, col = find

    for num in range(1, 10):
        if not running:
            label_status.config(text="⛔ Dihentikan manual")
            return False

        if is_safe(num, row, col):
            board[row][col] = num
            update_gui()
            root.after(5)

            if solve():
                return True

            # BACKTRACK
            board[row][col] = 0
            update_gui()
            root.after(5)

    return False

# ================= BUTTON =================
def start():
    global steps, running
    steps = 0
    running = True
    label_status.config(text="⏳ Running...")
    solve()

def stop():
    global running
    running = False

btn_start = tk.Button(root, text="START", command=start)
btn_start.grid(row=12, column=0, columnspan=4)

btn_stop = tk.Button(root, text="STOP", command=stop)
btn_stop.grid(row=12, column=5, columnspan=4)



# ================= INIT =================
original_cells = {(i, j) for i in range(9) for j in range(9) if board[i][j] != 0}

# ================= RUN =================
root.mainloop()