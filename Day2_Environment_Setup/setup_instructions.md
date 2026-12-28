# Day 2 – Environment Setup Instructions (Python, VS Code & Git)

## 1. Python Runtime Setup
1. Install Python 3.x from the official installer (verify *"Add Python to PATH"* is checked).
2. Confirm installation in VS Code terminal (`Ctrl + ~`):
   ```powershell
   python --version
   ```
   *(Verified on this workstation via `setup_check.py`.)*

---

## 2. Visual Studio Code (VS Code) Setup
1. Install **Visual Studio Code** and open the repository folder (`Atlassian-Codegeist-Week1`).
2. Install the official Microsoft **Python** extension (`ms-python.python`).
3. Select the installed Python interpreter (`Ctrl + Shift + P` -> **Python: Select Interpreter**).
4. Run `Day2_Environment_Setup/setup_check.py` using the top-right Run button or:
   ```powershell
   python Day2_Environment_Setup/setup_check.py
   ```

---

## 3. Git & GitHub Setup
1. Install **Git for Windows**.
2. Verify Git installation:
   ```powershell
   git --version
   ```
3. Configure your Git author identity (one-time setup if not already configured globally):
   ```powershell
   git config --global user.name "Your Name"
   git config --global user.email "your-email@example.com"
   ```
4. Verify remote repository link:
   ```powershell
   git remote -v
   ```
   Connected repository: `https://github.com/Gowtham18-2007/Open-hiring-challenge.git`
