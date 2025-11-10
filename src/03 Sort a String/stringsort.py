def sort_words(words):
  sorted_words = " ".join(sorted(words.split(), key=str.casefold))
  print(sorted_words)
sort_words("this Is my ATTEMPT at sorting some words")


