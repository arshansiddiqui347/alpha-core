import customtkinter as ctk
import finnhub
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading
import time
from datetime import datetime

# --- THEME COLORS (Fiery Ocean) ---
MOLTEN_LAVA = "#780000"
FLAG_RED = "#C1121F"
PAPAYA_WHIP = "#FDF0D5"
DEEP_SPACE = "#003049"
STEEL_BLUE = "#669BBC"

# --- BULLETPROOF API SETUP ---
API_KEY = "dcdcn79r01qnvjd70pe0dcdcn79r01qnvjd70peg" 
client = finnhub.Client(api_key=API_KEY)

class AlphaCoreApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Alpha-Core | Quant Engine")
        self.geometry("1100x750")
        self.configure(fg_color=DEEP_SPACE) 
        
        self.prices = []
        self.times = [] # Store times for X-axis
        self.ticker_symbol = "AAPL"
        self.is_running = False

        # --- UI LAYOUT ---
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color="#020f16")
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="ALPHA\nCORE", font=("Impact", 60), text_color=PAPAYA_WHIP, justify="left")
        self.logo.pack(pady=(40, 30), padx=20, anchor="w")

        self.label = ctk.CTkLabel(self.sidebar, text="Stock Ticker:", font=("Arial", 16, "bold"), text_color=STEEL_BLUE)
        self.label.pack(pady=(10, 5), padx=20, anchor="w")

        self.ticker_entry = ctk.CTkEntry(self.sidebar, placeholder_text="e.g. AAPL", font=("Arial", 16), fg_color=DEEP_SPACE, border_color=STEEL_BLUE)
        self.ticker_entry.pack(pady=5, padx=20, fill="x")

        self.start_btn = ctk.CTkButton(self.sidebar, text="START FEED", font=("Impact", 22), command=self.start_stream, fg_color=FLAG_RED, hover_color=MOLTEN_LAVA, text_color=PAPAYA_WHIP)
        self.start_btn.pack(pady=(20, 10), padx=20, fill="x")

        self.stop_btn = ctk.CTkButton(self.sidebar, text="STOP FEED", font=("Impact", 22), command=self.stop_stream, fg_color="#333", hover_color="#222", text_color=PAPAYA_WHIP, state="disabled")
        self.stop_btn.pack(pady=5, padx=20, fill="x")

        self.terminal = ctk.CTkTextbox(self.sidebar, font=("Courier", 12), text_color=STEEL_BLUE, fg_color="#000000", border_color=STEEL_BLUE, border_width=1)
        self.terminal.pack(pady=20, padx=20, fill="both", expand=True)
        self.log("System initialized.\nAwaiting connection...")

        # --- MAIN CHART AREA ---
        self.main_frame = ctk.CTkFrame(self, fg_color=DEEP_SPACE)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.price_label = ctk.CTkLabel(self.main_frame, text="$ ---.--", font=("Courier", 60, "bold"), text_color=FLAG_RED)
        self.price_label.pack(pady=(10, 10))

        self.fig, self.ax = plt.subplots(figsize=(8, 5), facecolor=DEEP_SPACE)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.main_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        # Initialize empty chart with labels
        self.setup_chart()

    def log(self, message):
        self.terminal.insert("end", f"> {message}\n")
        self.terminal.see("end")

    def setup_chart(self):
        """Configures the chart with axis labels and styling"""
        self.ax.clear()
        self.ax.set_facecolor(DEEP_SPACE)
        
        # Axis Labels
        self.ax.set_xlabel("Time (HH:MM:SS)", color=STEEL_BLUE, fontsize=12, fontname="Courier")
        self.ax.set_ylabel("Price (USD)", color=STEEL_BLUE, fontsize=12, fontname="Courier")
        
        # Styling
        self.ax.tick_params(colors=STEEL_BLUE, labelsize=10)
        self.ax.spines['bottom'].set_color(STEEL_BLUE)
        self.ax.spines['left'].set_color(STEEL_BLUE)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        
        # Grid
        self.ax.grid(True, color=STEEL_BLUE, linestyle='--', alpha=0.2)
        
        self.canvas.draw()

    def start_stream(self):
        symbol = self.ticker_entry.get().upper()
        if symbol:
            self.ticker_symbol = symbol
            self.prices = []
            self.times = []
            self.is_running = True
            self.start_btn.configure(state="disabled")
            self.stop_btn.configure(state="normal", fg_color=FLAG_RED, hover_color=MOLTEN_LAVA)
            self.log(f"Connecting to {self.ticker_symbol}...")
            
            thread = threading.Thread(target=self.update_data, daemon=True)
            thread.start()

    def stop_stream(self):
        self.is_running = False
        self.start_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled", fg_color="#333", hover_color="#222")
        self.log("Feed stopped.")

    def update_data(self):
        while self.is_running:
            try:
                quote = client.quote(self.ticker_symbol)
                price = quote['c'] 
                
                if price and price > 0:
                    self.prices.append(price)
                    self.times.append(datetime.now().strftime("%H:%M:%S"))
                    
                    if len(self.prices) > 50: 
                        self.prices.pop(0)
                        self.times.pop(0)
                        
                    self.after(0, self.update_ui, price)
                else:
                    self.after(0, self.log, f"Invalid ticker or no data for {self.ticker_symbol}")
                    self.after(0, self.stop_stream)
                    
            except Exception as e:
                self.after(0, self.log, f"Error: {e}")
                self.after(0, self.stop_stream)
            
            time.sleep(5)

    def update_ui(self, price):
        self.price_label.configure(text=f"${price:.2f}")
        self.log(f"[{self.times[-1]}] {self.ticker_symbol} : ${price:.2f}")
        
        # Update Chart
        self.ax.clear()
        self.ax.plot(self.times, self.prices, color=FLAG_RED, linewidth=3) 
        self.ax.fill_between(self.times, self.prices, color=FLAG_RED, alpha=0.1)
        
        # Auto-scale Y-axis
        if len(self.prices) > 1:
            min_price = min(self.prices)
            max_price = max(self.prices)
            padding = (max_price - min_price) * 0.2 
            if padding == 0: padding = 10 
            self.ax.set_ylim(min_price - padding, max_price + padding)
            self.ax.yaxis.set_major_formatter(plt.FormatStrFormatter('$%.2f'))

        # Axis Labels
        self.ax.set_xlabel("Time (HH:MM:SS)", color=STEEL_BLUE, fontsize=12, fontname="Courier")
        self.ax.set_ylabel("Price (USD)", color=STEEL_BLUE, fontsize=12, fontname="Courier")
        
        # Styling
        self.ax.set_facecolor(DEEP_SPACE)
        self.ax.tick_params(colors=STEEL_BLUE, labelsize=10)
        self.ax.spines['bottom'].set_color(STEEL_BLUE)
        self.ax.spines['left'].set_color(STEEL_BLUE)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.ax.grid(True, color=STEEL_BLUE, linestyle='--', alpha=0.2)
        
        # Rotate X-axis labels so they fit
        plt.setp(self.ax.get_xticklabels(), rotation=45, ha="right")
        
        self.fig.tight_layout() # Prevent label cutoff
        self.canvas.draw()

if __name__ == "__main__":
    app = AlphaCoreApp()
    app.mainloop()
