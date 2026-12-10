# 📈 Alpha-Core | Quantitative Trading Engine

A dual-layer financial analysis system. It features a high-performance C++ backtesting engine for historical data, and a real-time Python desktop GUI for live market tracking.

## 📸 Screenshots
![Alpha-Core Live Feed](./Screenshot%20(1536).png)
*(Real-time Apple (AAPL) feed with auto-scaling chart)*

## 📂 Repository Structure
- **`/cpp-backtester`**: The C++ source code and sample data for high-speed historical backtesting.
- **`/python-gui`**: The Python desktop application and CLI tool for real-time market data.

## 🧠 The Engineering

### 1. Python Desktop GUI (`python-gui/app.py`)
- **Live Data Ingestion:** Connects to the official Finnhub API to fetch real-time stock quotes.
- **Asynchronous Threading:** Uses Python's `threading` module to fetch data in the background, ensuring zero UI freezing.
- **Dynamic Auto-Scaling:** The Matplotlib chart dynamically calculates the Y-axis limits and formats them as USD, isolating micro-price fluctuations.
- **Custom UI:** Built with `customtkinter` using a custom "Fiery Ocean" color palette and condensed typography.
- **US Market Focus:** The live feed is specifically configured to pull real-time data for US-listed equities (e.g., AAPL, TSLA, NVDA) via the Finnhub free tier.

### 2. C++ Historical Backtester (`cpp-backtester/main.cpp`)
- **High-Speed Parsing:** Reads historical CSV data using standard C++ file streams.
- **Moving Average Strategy:** Calculates 50-day and 200-day Simple Moving Averages (SMA) to generate BUY/SELL signals.
- **Execution Benchmark:** Utilizes `<chrono>` to measure execution time, processing thousands of data points in milliseconds.
- **Data Compatibility:** Designed to parse standard CSV formats (e.g., from Yahoo Finance) for US stock tickers.

## 🛠️ Tech Stack
- **Python:** `customtkinter`, `finnhub-python`, `matplotlib`, `threading`
- **C++:** STL, File I/O, Chrono

## 🎯 Project Overview
This project was built to demonstrate the intersection of high-performance systems engineering (C++) and real-time data visualization (Python). It serves as a functional prototype for algorithmic trading infrastructure, showcasing how live market data can be ingested, processed, and visualized without relying on heavy third-party frameworks.

## 📂 Repository Structure
- **`/cpp-backtester`**: The C++ source code (`main.cpp`) and sample data (`data.csv`) for high-speed historical backtesting.
- **`/python-gui`**: The Python desktop application (`app.py`) and CLI tool (`live_ticker.py`) for real-time market data.

## 🚀 Live Web Demo
[Click here to launch the Alpha-Core Web Terminal](https://arshansiddiqui347.github.io/alpha-core/)

*(Note: The web demo uses a simulated data feed for demonstration purposes. To see the real Finnhub API in action, run the Python script locally.)*
