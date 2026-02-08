import cv2
import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

class StoreAnalytics:
    def __init__(self):
        self.customers = []
        self.products = []

    def add_customer(self, customer):
        self.customers.append(customer)

    def add_product(self, product):
        self.products.append(product)

    def track_customers(self, video_path):
        cap = cv2.VideoCapture(video_path)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            cv2.imshow("Customer Tracking", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

    def scrape_product_prices(self):
        for product in self.products:
            try:
                response = requests.get(product.url, timeout=5)
                soup = BeautifulSoup(response.text, 'html.parser')
                price_tag = soup.find('span', class_='price')

                if price_tag:
                    product.update_price(price_tag.text.strip())
                else:
                    product.update_price("N/A")

            except Exception as e:
                product.update_price("Error")

    def visualize_customer_time(self):
        ids = [c.id for c in self.customers]
        times = [c.time_spent for c in self.customers]

        plt.bar(ids, times, color="skyblue")
        plt.xlabel("Customer ID")
        plt.ylabel("Time Spent (minutes)")
        plt.title("Customer Time Spent Analysis")
        plt.show()

    def visualize_product_prices(self):
        names = []
        prices = []

        for p in self.products:
            names.append(p.name)
            try:
                value = float(p.price.replace('$', '').replace(',', ''))
            except:
                value = 0
            prices.append(value)

        plt.bar(names, prices, color="orange")
        plt.xlabel("Product")
        plt.ylabel("Price ($)")
        plt.title("Competitor Pricing Analysis")
        plt.show()
