# Console-Based To-Do List Application (Python)

This is a simple yet functional **To-Do List** application built using Python. It runs in the command-line interface (CLI) and allows the user to create, view, add, and delete tasks. All tasks are stored in a plain text file (`tasks.txt`), enabling persistence between sessions.

---

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
  - [Program Flow](#program-flow)
  - [Functions Explained](#functions-explained)
  - [Loop and Condition Logic](#loop-and-condition-logic)
  - [File Handling](#file-handling)
- [How to Run](#how-to-run)
- [Sample Usage](#sample-usage)
- [Future Improvements](#future-improvements)
- [Author](#author)
- [License](#license)

---

## Features

- Create a new task list
- Add new tasks at any time
- Delete specific tasks by name
- View all tasks with serial numbers
- Save and load tasks automatically using a `.txt` file
- Continuous loop for smooth interaction
- Case-insensitive input handling

---

## How It Works

### Program Flow

1. At launch, the program **loads tasks** from a file (`tasks.txt`) if it exists.
2. It enters a **continuous loop** that displays a menu asking the user to choose an operation.
3. Based on the input, it calls the appropriate function to:
   - Create new tasks
   - Add tasks
   - Delete tasks
   - View tasks
4. After any modification, it saves the updated list back to the file.
5. The loop continues until the user types `"exit"`.

---

### Functions Explained

#### `load_tasks()`
- Loads tasks from `tasks.txt` into the `tasks` list.
- Called only once at program start.

#### `save_tasks()`
- Writes the current `tasks` list to `tasks.txt`.
- Called after adding, deleting, or creating tasks.

#### `create_list()`
- Prompts the user to enter tasks one by one.
- Stops when the user types `"exit"` or `"0"`.
- Appends each task to the `tasks` list.
- Calls `save_tasks()` at the end.

#### `add_tasks()`
- Similar to `create_list()` but used to add to an existing list.
- Allows adding multiple tasks in one session.

#### `to_delete()`
- Prompts the user to enter the **exact name** of a task to remove.
- If the task exists, it removes it from the list.
- If not found, shows an error message.
- Ends on `"exit"` or `"0"`.

#### `todo()`
- Displays the full task list with serial numbers using `enumerate()`.
- Handles empty list display.

---

### Loop and Condition Logic

The entire application runs inside a `while True` infinite loop that only exits when the user types `"exit"` at the main menu.

```python
while True:
    select_operation = input("...").lower()

    if select_operation in ["0", "create"]:
        create_list()
    elif select_operation in ["1", "add"]:
        add_tasks()
    elif select_operation in ["2", "delete"]:
        to_delete()
    elif select_operation in ["4", "view"]:
        todo()
    elif select_operation == "exit":
        break
    else:
        print("Invalid input.")
