import tkinter as tk
from tkinter import messagebox
from analytics.store_analytics import StoreAnalytics
from models.customers import Customer
from models.products import Product

class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Retail Analytics System")
        self.root.geometry("500x400")

        self.store = StoreAnalytics()

        tk.Label(root, text="Smart Retail Analytics", font=("Arial", 18, "bold")).pack(pady=10)

        tk.Button(root, text="Add Sample Customers", width=30, command=self.add_customers).pack(pady=5)
        tk.Button(root, text="Add Sample Products", width=30, command=self.add_products).pack(pady=5)
        tk.Button(root, text="Track Customers (Video)", width=30, command=self.track_video).pack(pady=5)
        tk.Button(root, text="Scrape Product Prices", width=30, command=self.scrape_prices).pack(pady=5)
        tk.Button(root, text="Visualize Customer Data", width=30, command=self.show_customers).pack(pady=5)
        tk.Button(root, text="Visualize Product Prices", width=30, command=self.show_prices).pack(pady=5)

    def add_customers(self):
        c1 = Customer("C001")
        c1.add_time(20)

        c2 = Customer("C002")
        c2.add_time(12)

        self.store.add_customer(c1)
        self.store.add_customer(c2)

        messagebox.showinfo("Success", "Sample customers added")

    def add_products(self):
        p1 = Product("Product A", "https://example.com/productA")
        p2 = Product("Product B", "https://example.com/productB")

        self.store.add_product(p1)
        self.store.add_product(p2)

        messagebox.showinfo("Success", "Sample products added")

    def track_video(self):
        self.store.track_customers("data/store_footage.mp4")

    def scrape_prices(self):
        self.store.scrape_product_prices()
        messagebox.showinfo("Done", "Product prices scraped")

    def show_customers(self):
        self.store.visualize_customer_time()

    def show_prices(self):
        self.store.visualize_product_prices()
