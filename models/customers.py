class Customer:
    def __init__(self, customer_id):
        self.id = customer_id
        self.time_spent = 0

    def add_time(self, minutes):
        self.time_spent += minutes

    def get_info(self):
        return {
            "CustomerID": self.id,
            "TimeSpent": self.time_spent
        }
