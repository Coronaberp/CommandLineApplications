from random import randint
CIPHER = {
    'A': '⨀',
    'B': '♦',
    'C': '⊕',
    'D': '♣',
    'E': '⋄',
    'F': '◊',
    'G': '⌘',
    'H': '♠',
    'I': '♥',
    'J': '❖',
    'K': '✲',
    'L': '✱',
    'M': '☼',
    'N': '◆',
    'O': '♩',
    'P': '♪',
    'Q': '♬',
    'R': '♭',
    'S': '♨',
    'T': '☢',
    'U': '☣',
    'V': '★',
    'W': '☆',
    'X': '✰',
    'Y': '✪',
    'Z': '✪'
}

def encoder(word):
  word_length = len(word)
  word_split = []
  word_split[:0] = word
  uh = []

  for _ in range(word_length):
    num = randint(0, word_length-1)
    while num in uh:
      num = randint(0, word_length-1)
    uh.append(num)
      
  for j in uh:
    word_split.append(word_split[uh[j]])
    word_split.remove(word_split[uh[j]])

  encoded_message = []
  for char in word_split:
          encoded_message.append(CIPHER[char.upper()])

  word = "".join(encoded_message)
  return word

def main():
  user_input = input("Enter a sentence: ")
  words = user_input.split(' ')
  for word in range(len(words)):
    words[word] = encoder(words[word])
  final_message = " ".join(words)
  print(final_message)

main()
