import time
import random
from prometheus_client import start_http_server, Counter

# Метрики нашого магазину
ORDERS_TOTAL = Counter('shop_orders_total', 'Total processed orders', ['category', 'status'])
REVENUE_TOTAL = Counter('shop_revenue_total', 'Total revenue', ['category'])

CATEGORIES = ["Electronics", "Clothing", "Books", "Home & Kitchen", "Sports"]
STATUSES = ["SUCCESS", "WARNING", "ERROR"]

def simulate_order():
    status = random.choice(STATUSES)
    category = random.choice(CATEGORIES)
    ORDERS_TOTAL.labels(category=category, status=status).inc()
    
    if status == "SUCCESS":
        amount = round(random.uniform(10.0, 500.0), 2)
        REVENUE_TOTAL.labels(category=category).inc(amount)
        print(f"[METRIC] Order SUCCESS: {category} (+${amount})")
    else:
        print(f"[METRIC] Order status: {status} in {category}")

if __name__ == '__main__':
    # Слухаємо порт 9091 всередині контейнера
    start_http_server(9091)
    print("Metrics server started on port 9091...")
    while True:
        simulate_order()
        time.sleep(random.uniform(1.0, 3.0))
