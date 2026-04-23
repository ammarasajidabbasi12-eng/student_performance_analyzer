# 📊 Student Data Cleaning & Analysis

## 📌 Overview

This project demonstrates how to clean and analyze messy student data using Python and pandas.

---

## 🧠 Problem

The dataset contains:

* Inconsistent names (uppercase/lowercase issues)
* Scores stored as text
* Invalid values (e.g., "seventy")
* Missing values

---

## 🧹 Data Cleaning

Steps performed:

* Removed extra spaces using `.str.strip()`
* Standardized text using `.str.lower()`
* Converted scores using `pd.to_numeric(errors="coerce")`
* Replaced invalid values with `NaN`
* Filled missing values

---

## ⚙️ Feature Engineering

* Created a `pass_fail` column:

  * Pass if score ≥ 60
  * Fail otherwise

---

## 📊 Analysis

* Top student identified
* Average score calculated
* Students grouped by city

---

## 🛠️ Tools Used

* Python
* Pandas
* Matplotlib

---

## 🚀 How to Run

```bash
pip install pandas matplotlib
python cleaning.py
```

---

## 📌 Key Learning

Real-world data is messy and must be cleaned before analysis.

---

## 👤 Author

Ammara Sajid
