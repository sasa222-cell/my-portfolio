sentences = ["hello world", "python programming", "map and lambda"]
word_lengths = list(map(lambda s: list(map(len, s.split())), sentences))
print(word_lengths)