# 🏥 Healthcare Analytics & Doctor Intelligence System

## 📌 Overview

The **Healthcare Analytics & Doctor Intelligence System** is a SQL-centric data analytics project designed to extract meaningful insights from healthcare data. It focuses on advanced SQL techniques, relational database design, and backend integration using Flask.

Unlike basic CRUD applications, this project emphasizes **analytics, performance evaluation, and real-world data querying scenarios**.

---

## 🎯 Problem Statement

Healthcare systems generate large volumes of relational data across doctors, patients, hospitals, and appointments. However, deriving actionable insights such as:

* Doctor performance
* Hospital efficiency
* Patient behavior patterns

requires **advanced SQL skills and optimized database design**.

This project solves that by building a **data-driven analytics system** powered by SQL.

---

## 🛠️ Tech Stack

| Layer     | Technology             |
| --------- | ---------------------- |
| Backend   | Flask (Python)         |
| Database  | MySQL                  |
| Frontend  | HTML, CSS              |
| Connector | mysql-connector-python |

---

## 🧱 Database Design

The system follows **3NF (Third Normal Form)** for optimal data integrity and scalability.

### 📊 Tables:

* `doctors`
* `specialties`
* `hospitals`
* `doctor_hospital` (Many-to-Many)
* `patients`
* `appointments`
* `reviews`

### 🔑 Key Features:

* Primary & Foreign Keys
* Data constraints (CHECK, ENUM)
* Realistic relationships
* Scalable schema design

---

## 📈 Key SQL Features Used

This project strongly demonstrates **advanced SQL capabilities**:

### 🔹 Joins

* INNER JOIN
* LEFT JOIN

### 🔹 Aggregations

* `COUNT()`, `AVG()`
* `GROUP BY`, `HAVING`

### 🔹 Window Functions

* `RANK()`
* `DENSE_RANK()`

### 🔹 Common Table Expressions (CTEs)

* Used for modular and readable analytics queries

### 🔹 Derived Metrics

* Doctor Performance Score:

```sql
(COUNT(appointments)*0.4 + AVG(rating)*0.6)
```

### 🔹 Indexing

* Optimized query performance on:

  * Foreign keys
  * Frequently filtered columns

---

## 📊 Core Analytics Implemented

### 🥇 Top Doctors per Specialty

* Uses **window functions**
* Ranks doctors within each specialization

---

### 📉 Doctor Performance Score

* Combines:

  * Number of appointments
  * Average patient rating
* Produces a **business-driven ranking metric**

---

### 🏥 Hospital Performance Analysis

* Measures hospital load via appointment counts

---

### 👤 Patient Visit Frequency

* Identifies frequent patients using aggregation + HAVING

---

## 🌐 Application Features

### 🏠 Home Page

* Navigation to different modules

### 👨‍⚕️ Doctors Page

* Displays doctor data with specialization & experience

### 📊 Analytics Dashboard

* Shows ranked doctor performance
* Displays derived metrics

### 🥇 Top Doctors Page

* Top 3 doctors per specialty using window functions

### 🧪 SQL Query Executor (Key Feature)

* Allows users to run custom SQL queries
* Displays results dynamically

---

## ⚡ Performance Optimization

Indexes are created to improve:

* JOIN performance
* Query filtering speed
* Aggregation efficiency

Example:

```sql
CREATE INDEX idx_appointments_doctor ON appointments(doctor_id);
```

---

## 📂 Project Structure

```
healthcare-sql-analytics/
│── app.py
│── db_config.py
│── schema.sql
│── sample_data.sql
│── advanced_queries.sql
│── indexes.sql
│── requirements.txt
│── README.md
│
├── templates/
│   ├── index.html
│   ├── doctors.html
│   ├── analytics.html
│   ├── top_doctors.html
│   ├── query.html
│
├── static/
│   ├── style.css
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/healthcare-sql-analytics.git
cd healthcare-sql-analytics
```

---

### 2️⃣ Setup Database (MySQL)

Open MySQL Workbench or CLI and run:

```sql
SOURCE schema.sql;
SOURCE sample_data.sql;
SOURCE indexes.sql;
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Database Connection

Update `db_config.py`:

```python
host="localhost"
user="root"
password="YOUR_PASSWORD"
database="healthcare_db"
```

---

### 5️⃣ Run Application

```bash
python app.py
```

---

### 6️⃣ Open in Browser

```
http://127.0.0.1:5000/
```

---

## 📸 Screenshots

> Add screenshots here for better presentation

* Home Page
* Doctors Listing
* Analytics Dashboard
* SQL Query Executor

---

## 🚀 Why This Project Stands Out

* Strong emphasis on **SQL analytics (not CRUD)**
* Real-world relational database design
* Advanced SQL concepts (CTEs, window functions)
* Performance optimization with indexing
* Backend integration with Flask
* Interactive SQL execution interface

---

## 📌 Future Enhancements

* Data visualization (Chart.js / Power BI)
* Stored procedures & triggers
* Role-based access control
* Deployment on cloud (AWS / Render)

---

## 👨‍💻 Author

**Gautham Ratiraju**

---

## ⭐ If you found this useful

Give it a star ⭐ on GitHub and feel free to fork!
