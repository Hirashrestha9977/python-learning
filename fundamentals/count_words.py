
stop_words = ["a", "an", "the", "and", "or", "but", "is", "are", "was", "were", "in", "on", "at", "to", "of"]   

def count_words(text) -> dict:
  dict = {}
  words = text.lower().split()
  for word in words:
    if word == " ": continue
    if word in stop_words: continue
    if word in dict:
      dict[word] += 1
    else:
      dict[word] = 1

  return dict

