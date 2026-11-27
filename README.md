# Personal Expense Tracker (C Project)

A beginner-friendly console application built for 1st-semester Computer Science students.

## Features
1. **Main Menu**: Interactive `while` loop with `switch-case` (Options 1–5).
2. **Array of Structures**: Stores up to 100 expenses (`date`, `category`, `amount`, `note`).
3. **Category Selection**: Safe menu selection (Food, Transport, Study, Others) preventing typos.
4. **Budget Alerts**:
   - Safe status if spending < 80%
   - Warning alert if spending >= 80% of budget
   - Danger alert if spending > 100% of budget
5. **Summary & Analytics**: Grand total, category-wise breakdown, and single highest expense finder.
6. **Persistent File I/O**: Automatically loads from and saves to `expenses.txt`.

## How to Compile and Run

### Option 1: Code::Blocks (Most Recommended for 1st Semester)
1. Open Code::Blocks.
2. Go to **File -> Open...** and select `main.c`.
3. Press **F9** (or click **Build and Run**).

### Option 2: Dev-C++
1. Open Dev-C++.
2. Open `main.c`.
3. Press **F11** (Compile & Run).

### Option 3: Command Line (GCC / MinGW / Linux / Mac)
```bash
gcc main.c -o expense_tracker
./expense_tracker
```
*(On Windows Command Prompt: `expense_tracker.exe`)*

### Option 4: Online C Compiler
If you don't have a local IDE installed right now, copy-paste `main.c` into [OnlineGDB](https://www.onlinegdb.com/online_c_compiler) and click **Run**.
