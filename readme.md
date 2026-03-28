# 📈 Stock Analysis Project

A simple Python project that creates stock data, saves it to a CSV file, calculates a **5-day Moving Average (MA)**, and shows the result in a line chart.

## 🚀 Project Overview

This project uses **Pandas** and **Matplotlib** to:

* create 50 days of stock data
* save the data in a CSV file
* read the CSV file again
* calculate moving average
* plot **Close Price** and **MA** on a chart

The program generates a file named **`stock50.csv`** and then displays a graph titled **Stock Analysis**.

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib

## 📂 Files

* `final.py` → main Python code
* `stock50.csv` → generated CSV file
* `chart.png` → output chart screenshot

## 📋 What the Code Does

### 1. Create Date Range

The program creates 50 dates starting from `2026-03-01`.

### 2. Generate Stock Prices

It creates sample **Open** and **Close** stock prices.

### 3. Save Data to CSV

The generated stock data is saved in:

```csv
stock50.csv
```

### 4. Calculate Moving Average

The code calculates a **5-day moving average** using the `Close` column.

### 5. Plot the Graph

The graph shows:

* **Close** price line
* **MA** (Moving Average) line

## 📸 Output Screenshot

![Stock Analysis Chart](chart.png)

## ▶️ How to Run

```bash
python final.py
```

## 📦 Install Required Libraries

```bash
pip install pandas matplotlib
```

## 📊 Example Output

The chart displays the stock trend with moving average, which helps in understanding the overall direction of prices.

## 🧠 Concepts Used

* DataFrame creation
* CSV file handling
* Rolling mean
* Data visualization
* Stock trend analysis

## ✍️ Author

Dhruv Prajapati
"# projects-10" 
