#  Student Expense Tracker

A lightweight command-line expense management system built in Python that helps students track spending, monitor budgets, and gain insights into their financial habits.

---

##  Overview

College students often make multiple small transactions every day—food, travel, stationery, mobile recharges, and more. These expenses can quickly add up, making it difficult to understand where money is being spent.

The **Student Expense Tracker** provides a simple and efficient solution that allows users to:

* Record expenses
* View spending history
* Calculate total expenditure
* Identify the highest spending category
* Monitor monthly budgets
* Receive proactive budget alerts

The application runs entirely in the terminal and requires no database, internet connection, or external frameworks.

---

##  Features

### Add Expense

Store an expense with:

* Date
* Amount
* Category

###  View Expenses

Display all recorded transactions in a structured format.

###  Total Spending

Calculate the total amount spent across all recorded expenses.

###  Top Spending Category

Identify the category where the highest amount of money has been spent.

###  Monthly Budget Tracking

Set a monthly budget and compare spending against it.

###  Smart Budget Alerts

Receive warnings based on budget utilization:

| Budget Usage | Alert               |
| ------------ | ------------------- |
| < 70%        | 🟢 Safe Zone        |
| 70% – 89%    | 🟡 Slow Down        |
| 90% – 99%    | 🟠 Critical Warning |
| ≥ 100%       | 🔴 Budget Exceeded  |

###  Remaining Budget Analysis

Shows the remaining budget and recommended spending capacity.

---

##  Technologies Used

* Python
* Lists
* Dictionaries
* Functions
* Loops
* Conditional Statements
* Input Validation

No external libraries or databases are required.

---

##  Project Structure

```text
Student-Expense-Tracker/
│
├── expense_tracker.py
├── README.md
```

---

##  How to Run

### Clone the Repository

```bash
git clone https://github.com/your-username/student-expense-tracker.git
```

### Navigate to the Project Folder

```bash
cd student-expense-tracker
```

### Run the Program

```bash
python expense_tracker.py
```

---

##  Sample Output
<img width="822" height="734" alt="Screenshot (1186)" src="https://github.com/user-attachments/assets/53ddaf85-f7de-42fa-bd6c-164dcc732c1a" />




##  Future Enhancements

* Persistent file storage
* CSV export functionality
* Monthly expense reports
* Category-wise analytics dashboard
* Spending trend analysis
* AI-powered budgeting recommendations

---

##  Learning Outcomes

This project helped strengthen my understanding of:

* Python programming fundamentals
* Data structures (Lists & Dictionaries)
* Modular programming using functions
* Input validation
* Budget analysis and financial data processing
* Problem-solving through software design

---

