products = [" laptop ", "phone ", " tablet", "camera "]
cleaned_products = list(map(lambda p: p.strip().title(), products))
print(cleaned_products)