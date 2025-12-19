# 💙 Personal Expense Tracker Management System

## 📌 Project Overview
The *Digital Diary Tracker* is a Python-based desktop application developed using *Tkinter* and *SQLite*.  
It helps users securely manage their daily diary entries, track income and expenses, plan weekly and monthly activities, and export financial data to CSV files.

This project is ideal for *mini-projects, academic submissions, and portfolio demonstrations, especially for students learning **Python GUI development*.

---

## 🎯 Objectives
- Provide a simple and attractive digital diary interface  
- Enable secure user login and registration  
- Allow daily income and expense entry with notes  
- Display weekly and monthly summaries  
- Export expense data to CSV (full data or date range)  
- Maintain user data securely using a database  

---

## 🛠 Technology Stack

| Component | Technology |
|--------|-----------|
| Programming Language | Python 3 |
| GUI Framework | Tkinter, ttk |
| Database | SQLite (via database.py) |
| Charts & Visualization | Matplotlib |
| File Export | CSV |
| Date Handling | datetime, calendar |

---

## 🧩 System Architecture

User Interface (Tkinter) ↓ Application Logic (Python Functions) ↓ Database Layer (database.py + SQLite)

- *UI Layer*: Windows, buttons, forms, navigation  
- *Logic Layer*: Login, validation, navigation, exports  
- *Database Layer*: Stores users and diary entries  

---

## ✨ Application Features

### 🔐 User Authentication
- Secure login with username and password  
- New user registration  
- Prevents duplicate usernames  

### 🏠 Home Dashboard
After login, users can access:
- Daily Entry  
- Weekly Planner  
- Monthly Planner  
- Expense Tracker  

---

## 📄 Module Description

### 1️⃣ Login Page
- Username & password input  
- Validates credentials using database.login_user()  
- Redirects to Home Page on success  

### 2️⃣ Sign-Up Page
- New user account creation  
- Uses database.register_user()  
- Displays success/error messages  

### 3️⃣ Daily Entry Page
Users can add:
- Date (auto-filled)  
- Type (Income / Expense)  
- Category  
- Amount  
- Notes  

Data stored using:

database.add_entry(user_id, date, type, category, amount, note)

---

### 4️⃣ Weekly Planner (Read-Only)
- Displays current week (Mon–Sun)  
- Groups entries by weekday  
- Shows daily income & expense  

---

### 5️⃣ Monthly Planner
- Calendar-based monthly view  
- Displays entries on respective dates  
- Uses calendar.monthcalendar()  

---

### 6️⃣ Expense Tracker
- Displays all income & expense records  
- Shows date, type, category, amount, and notes  
- Scrollable list  

#### Export Options:
1. Export all data to CSV  
2. Export by date range  

Database functions used:

database.export_all_csv() database.export_csv_by_date()

---

## 📊 Charts & Visualization
- Weekly & Monthly *Pie Charts*
- Category-wise *Bar Chart*
- Soft gray-themed colors
- No bright red or green colors used  

---

## 🗄 Database Design

### Users Table
| Column | Type |
|------|------|
| id | INTEGER (Primary Key) |
| username | TEXT |
| password | TEXT (hashed) |

### Entries Table
| Column | Type |
|------|------|
| id | INTEGER (Primary Key) |
| user_id | INTEGER (Foreign Key) |
| date | TEXT (YYYY-MM-DD) |
| type | TEXT (Income / Expense) |
| category | TEXT |
| amount | REAL |
| note | TEXT |

---

## 📂 Project Structure

Digital-Diary-Tracker/ │ ├── tracker.py        # Main application (UI & logic) ├── database.py       # Database operations ├── diary_tracker.db  # SQLite database (auto-created) ├── README.md         # Project documentation

---

## ▶ How to Run the Project

1. Install *Python 3.8 or above*
2. Install required library:

pip install matplotlib

3. Run the application:

python tracker.py

---

## 🎓 Learning Outcomes
- GUI development using Tkinter  
- Database handling with SQLite  
- CRUD operations  
- Data visualization using Matplotlib  
- Structuring a real-world Python project  

---

## 🚀 Future Enhancements
- Password encryption  
- Mobile version support  
- Cloud database integration  
- Advanced financial analytics  

---

## 👩‍💻 Developed By
*ASHISH  
Internship Project – Python Desktop Application  

---

📌 *Note*  
This is a desktop-based application developed for learning and internship purposes
