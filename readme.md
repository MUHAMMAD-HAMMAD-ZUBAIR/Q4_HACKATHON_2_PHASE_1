
# 📝 Todo In-Memory Python Console App (Phase I)

🚀 **Spec-Driven • Agentic Development • Console-Based Application**

> A fully interactive **Python CLI Todo App** that stores tasks **in memory**, built using **Claude Code + Spec-Kit Plus**, following **clean code principles** and **Agentic Dev Stack workflow**.

---

## 👤 Author & Branding

👨‍💻 **Created by:**  
## **MUHAMMAD HAMMAD ZUBAIR**

💡 *Full-Stack Developer • AI Engineer • Educator*

---

## 🎯 Project Objective

The purpose of **Phase I** is to build a **basic-level command-line Todo application** that:

- Runs entirely in the **terminal**
- Stores all tasks **in memory**
- Uses **spec-driven development**
- Is **interactive, clean, and beginner-friendly**
- Implements **all required core features**

This project is evaluated **not only on code**, but also on:
- Specifications
- Planning
- Prompts
- Iterations
- Agentic workflow usage

---

## ✅ Phase I – Required Features (All Implemented)

| Feature | Status |
|------|------|
| ➕ Add Task | ✅ |
| 👀 View Tasks | ✅ |
| ✏️ Update Task | ✅ |
| ❌ Delete Task | ✅ |
| ✅ Mark Complete / Incomplete | ✅ |

✔️ **No database**  
✔️ **No file storage**  
✔️ **In-memory only (as required)**

---

## 🧠 Development Methodology (Very Important)

This project strictly follows the **Agentic Dev Stack workflow**:

```

Specification Writing
↓
Architecture & Planning
↓
Task Breakdown
↓
Implementation via Claude Code

```

🚫 **No manual coding allowed**  
🤖 All code generated & refined using **Claude Code**  
📐 Specs written using **Spec-Kit Plus**

---

## 📘 Learn More About Spec-Kit & Agentic Development

🔗 **Spec-Kit & Agent Factory (Official):**  
👉 https://agentfactory.panaversity.org/

🔗 **Full Detailed Project Documentation:**  
👉 https://docs.google.com/document/d/1KHxeDNnqG9uew-rEabQc5H8u3VmEN3OaJ_A1ZVVr9vY/edit?usp=sharing

---

## 🛠️ Technology Stack

| Tool | Purpose |
|----|-------|
| 🐍 Python 3.13+ | Core language |
| ⚡ UV | Fast Python environment & dependency manager |
| 🎨 Rich | Beautiful CLI UI |
| 🎛️ InquirerPy | Interactive menus |
| 🤖 Claude Code | Agentic code generation |
| 📐 Spec-Kit Plus | Specification writing |

---

## 🗂️ Project Structure

```

todo-in-memory-app/
│
├── Constitution.md
│
├── specs/
│   ├── phase1_spec.md
│   ├── phase1_plan.md
│   └── spec_history/
│
├── src/
│   ├── todo_app.py
│   └── models/
│       └── task.py
│
├── README.md
├── CLAUDE.md
└── pyproject.toml

````

---

## 📦 Folder Explanation

### 📜 Constitution.md
Defines:
- Coding rules
- Quality standards
- Agent behavior constraints

---

### 📂 specs/
Contains:
- `/sp.specify` files
- `/sp.plan` files
- Full **specification history**
✔️ Used for grading & review

---

### 📦 src/
Application source code:
- `todo_app.py` → Main CLI app
- `models/task.py` → Business logic (Task & TaskList)

---

### 🤖 CLAUDE.md
Instructions for Claude Code:
- How to generate code
- What rules to follow
- How iterations are handled

---

## 🎨 CLI User Experience (UI/UX)

✨ Fully interactive terminal UI:

- 📋 Clean main menu
- ⌨️ Keyboard-friendly prompts
- 🎯 Arrow-key task selection
- 🟢 Task status indicators
- ❓ Confirmation dialogs
- 📊 Rich tables

💥 Easy to use  
💥 Beginner-friendly  
💥 Professional look

---

## 🚀 Complete Setup Guide (A-to-Z)

### 1️⃣ Clone the Repository
```bash
git clone <your-repository-url>
cd todo-in-memory-app
````

---

### 2️⃣ Ensure Python Version

```bash
python --version
```

✅ Must be **Python 3.13 or higher**

---

### 3️⃣ Install UV (If Not Installed)

```bash
pip install uv
```

---

### 4️⃣ Create Virtual Environment

```bash
uv venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

---

### 5️⃣ Install Required Dependencies

```bash
uv pip install rich InquirerPy
```

---

### 6️⃣ Run the Application


```bash
cd src
```

```bash
python todo_app.py
```

🎉 Your Todo App will start in the terminal!

---

## 🧪 Testing & Validation

✔️ Manual CLI testing
✔️ All edge cases handled:

* Empty task list
* Invalid input
* Cancel actions
* Keyboard interrupts

✔️ Fully matches **Phase I acceptance criteria**

---

## 📋 Phase I Requirement Checklist

| Requirement             | Status |
| ----------------------- | ------ |
| In-memory storage       | ✅      |
| 5 core features         | ✅      |
| CLI-based app           | ✅      |
| Spec-driven development | ✅      |
| Agentic workflow        | ✅      |
| Clean code              | ✅      |
| Proper structure        | ✅      |
| Python 3.13+            | ✅      |
| UV usage                | ✅      |
| Claude Code             | ✅      |
| Spec-Kit Plus           | ✅      |

---

## 🔮 Upcoming Phases

🚧 **Phase II – Full Stack Web App**
🤖 **Phase III – AI Todo Chatbot**
☸️ **Phase IV – Local Kubernetes**
☁️ **Phase V – Cloud Deployment**

---

## 🏁 Final Words

This project is:

✅ Requirement-compliant
✅ Professionally structured
✅ Agentic & spec-driven
✅ Ready for evaluation


## 🖥️ Sample Terminal Output (Live App Demo)

Below is a **sample run** of the application to show how the Todo App works inside the terminal 👇

---

### ▶️ App Start

```text
╭──────────────────────────────────────────╮
│   📝 Welcome to the Enhanced Todo App!   │
╰──────────────────────────────────────────╯

1. ➕ Add task
2. 👀 View tasks
3. ✏️ Update task
4. ❌ Delete task
5. ✅ Mark task as complete/incomplete
6. 🚪 Exit

Choose an option (default: 6): 1
```

---

### ➕ Adding a Task

```text
Enter task description: Learn Python CLI apps 🚀
✓ Task added successfully!

Press Enter to continue...
```

---

### ➕ Adding Another Task

```text
Choose an option: 1
Enter task description: Build Todo App using Spec-Kit 🧠
✓ Task added successfully!

Press Enter to continue...
```

---

### 👀 Viewing Tasks

```text
Choose an option: 2
```

```text
┏━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ # ┃ Status   ┃ Description                  ┃
┡━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ 1 │ ✗ Pending│ Learn Python CLI apps 🚀     │
│ 2 │ ✗ Pending│ Build Todo App using Spec-Kit│
└───┴──────────┴──────────────────────────────┘
```

---

### ✅ Mark Task as Complete (Interactive Selection)

```text
Choose an option: 5

? Select task to mark complete/incomplete:
❯ 1. [✗] Learn Python CLI apps 🚀
  2. [✗] Build Todo App using Spec-Kit 🧠
  Cancel
```

```text
✓ Task marked as completed!

Press Enter to continue...
```

---

### 👀 View Updated Tasks

```text
Choose an option: 2
```

```text
┏━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ # ┃ Status   ┃ Description                  ┃
┡━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ 1 │ ✓ Done   │ Learn Python CLI apps 🚀     │
│ 2 │ ✗ Pending│ Build Todo App using Spec-Kit│
└───┴──────────┴──────────────────────────────┘
```

---

### ✏️ Update a Task

```text
Choose an option: 3

? Select task to update:
❯ 2. [✗] Build Todo App using Spec-Kit 🧠
  Cancel
```

```text
Current task: Build Todo App using Spec-Kit 🧠
Enter new task description: Build Todo App using Agentic Dev Stack 🤖
✓ Task updated successfully!

Press Enter to continue...
```

---

### ❌ Delete a Task (With Confirmation)

```text
Choose an option: 4

? Select task to delete:
❯ 1. [✓] Learn Python CLI apps 🚀
  Cancel
```

```text
Are you sure you want to delete 'Learn Python CLI apps 🚀'? (y/N): y
✓ Task deleted successfully!

Press Enter to continue...
```

---

### 🚪 Exit Application

```text
Choose an option: 6
👋 Goodbye!
```

---

## 🎉 User Experience Summary

✔️ Fully interactive
✔️ Keyboard-friendly
✔️ Clear prompts
✔️ Emoji-enhanced feedback
✔️ Professional CLI look

💯 **Beginner-friendly & evaluator-friendly**

---


### 🔥 Built with passion by

## **MUHAMMAD HAMMAD ZUBAIR** 💙



