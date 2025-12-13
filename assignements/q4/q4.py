words = ["python", "lambda", "programming", "map", "function"]
char_tuples = list(map(lambda w: (w[0], w[-1]), words))
print(char_tuples)