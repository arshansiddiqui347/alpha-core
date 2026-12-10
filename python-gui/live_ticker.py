import finnhub
import time
import os

# --- BULLETPROOF API SETUP ---
API_KEY = "dcdcn79r01qnvjd70pe0dcdcn79r01qnvjd70peg" 
client = finnhub.Client(api_key=API_KEY)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print("=====================================")
    print("   ALPHA-CORE | LIVE MARKET FEED     ")
    print("=====================================")

def main():
    clear_screen()
    print_banner()
    
    symbol = input("Enter a stock ticker (e.g., AAPL, TSLA, NVDA): ").upper()
    if not symbol:
        symbol = "AAPL"

    print(f"\nFetching live data for {symbol}. Press Ctrl+C to stop.\n")

    try:
        while True:
            # Fetch the quote from Finnhub
            quote = client.quote(symbol)
            current_price = quote['c'] 
            
            if current_price and current_price > 0:
                current_time = time.strftime("%H:%M:%S")
                print(f"[{current_time}] {symbol} : ${current_price:.2f}")
            else:
                print(f"[{time.strftime('%H:%M:%S')}] Invalid ticker or no data for {symbol}.")
            
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\nFeed stopped.")
    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()
