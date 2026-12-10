#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <chrono>

struct Candle { std::string date; double close; };

int main() {
    auto start = std::chrono::high_resolution_clock::now();
    std::ifstream file("data.csv");
    
    if (!file.is_open()) {
        std::cerr << "Error: Could not open data.csv\n";
        return 1;
    }

    std::vector<Candle> data;
    std::string line;
    std::getline(file, line); // Skip header

    while (std::getline(file, line)) {
        std::stringstream ss(line);
        std::string date, open, high, low, closeStr, adjClose, volume;
        
        std::getline(ss, date, ',');
        std::getline(ss, open, ',');
        std::getline(ss, high, ',');
        std::getline(ss, low, ',');
        std::getline(ss, closeStr, ',');
        std::getline(ss, adjClose, ',');
        std::getline(ss, volume, ',');

        if (!date.empty()) {
            data.push_back({date, std::stod(closeStr)});
        }
    }

    // Strategy: 3-day and 5-day moving averages
    int shortW = 3, longW = 5;
    double cash = 10000.0;
    int shares = 0;
    bool holding = false;

    std::cout << "--- Running Backtest ---\n";

    for (size_t i = longW; i < data.size(); ++i) {
        double shortSum = 0, longSum = 0;
        for (size_t j = i - shortW; j < i; ++j) shortSum += data[j].close;
        for (size_t j = i - longW; j < i; ++j) longSum += data[j].close;
        
        double shortSMA = shortSum / shortW;
        double longSMA = longSum / longW;

        if (shortSMA > longSMA && !holding) {
            shares = cash / data[i].close;
            cash -= shares * data[i].close;
            holding = true;
            std::cout << "BUY  at " << data[i].date << " | $" << data[i].close << "\n";
        } 
        else if (shortSMA < longSMA && holding) {
            cash += shares * data[i].close;
            shares = 0;
            holding = false;
            std::cout << "SELL at " << data[i].date << " | $" << data[i].close << "\n";
        }
    }

    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double, std::milli> time = end - start;

    std::cout << "------------------------\n";
    std::cout << "Final Cash: $" << cash << "\n";
    std::cout << "Time: " << time.count() << " ms\n";
    return 0;
}
