import pandas as pd
import matplotlib.pyplot as plt


dates = pd.date_range(start="2026-03-01", periods=50)

open_price = []
close_price = []

price = 100

for i in range(50):
    op = price + i * 0.5          
    cp = op + (i % 5)       
    open_price.append(round(op, 2))
    close_price.append(round(cp, 2))


df = pd.DataFrame({
    "Date": dates,
    "Open": open_price,
    "Close": close_price
})


df.to_csv("stock50.csv", index=False)

print("CSV file created: stock50.csv")


df = pd.read_csv("stock50.csv")


df["MA"] = df["Close"].rolling(5).mean()

print(df)

plt.plot(df["Date"], df["Close"], label="Close")
plt.plot(df["Date"], df["MA"], label="MA")
plt.title("Stock Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.show()
