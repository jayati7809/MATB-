
# Moving Average Trading Bot (MATB)

This project implements a simplified algorithmic trading system that analyzes historical stock price data, generates buy/sell signals using Moving Average Crossover strategies, and calculates the maximum possible profit using a dynamic programming approach.

## 🚀 Features
- Loads and processes real historical stock price data from CSV.
- Implements **Short-Term vs Long-Term Moving Average Strategy** to identify buy/sell points.
- Calculates **maximum profit** with multiple buy-sell opportunities.
- Modular project structure for easy extension and strategy customization.

## 📂 Project Structure
MATB/
│
├── data/
│ └── AAPL.csv # Historical stock price data
│
├── data_loader.py # Loads and cleans dataset
├── strategies.py # Buy/Sell signal strategy logic
├── profit_maximization.py # Dynamic programming based profit calculation
└── main.py # Entry point to run trading simulation

## 🔁 Workflow Diagram

```mermaid
flowchart TD

A[Start] --> B[Load Stock Data (AAPL.csv)]
B --> C[Clean & Prepare Data]
C --> D[Apply Trading Strategy]
D --> E[Generate Buy/Sell Signals]
E --> F[Calculate Profit / Loss]
F --> G[Display / Print Results]
G --> H[End]
