
stop_words = ["i", "it", "that", "so", "can", "a", "an", "the", "and", "or", "but", "is", "are", "was", "were", "in", "on", "at", "to", "of"]   

def count_words(text) -> dict:
  word_dict = {}
  words = text.lower().split()
  for word in words:
    if word == " ": continue
    if word in stop_words: continue
    if word in word_dict:
      word_dict[word] += 1
    else:
      word_dict[word] = 1

  new_dict = dict(sorted(word_dict.items(), key=lambda item: item[1], reverse=True) [:10 ])
  return new_dict

with open("fundamentals/sample.txt") as f:
   text = f.read()
print(count_words(text))