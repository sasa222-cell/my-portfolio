numbers = [10, 20, 30, 40, 50]
if max(numbers) - min(numbers) != 0:
    normalized = list(map(lambda x: (x - min(numbers)) / (max(numbers) - min(numbers)), numbers))
else:
    normalized = [0] * len(numbers)
print(normalized)