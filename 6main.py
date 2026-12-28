products = [
    "olma:12000",
    "non:4000",
    "banan:25000",
    "sut:10000",
    "go'sht:85000"
]


def check_product(product: str):
    name, price = product.split(":")
    return int(price) > 15000


filtered_products = list(filter(check_product, products))
print(filtered_products)
