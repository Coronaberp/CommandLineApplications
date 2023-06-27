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
    'Z': '♕'
}

DECIPHER = {
    '⨀': 'A',
    '♦': 'B',
    '⊕': 'C',
    '♣': 'D',
    '⋄': 'E',
    '◊': 'F',
    '⌘': 'G',
    '♠': 'H',
    '♥': 'I',
    '❖': 'J',
    '✲': 'K',
    '✱': 'L',
    '☼': 'M',
    '◆': 'N',
    '♩': 'O',
    '♪': 'P',
    '♬': 'Q',
    '♭': 'R',
    '♨': 'S',
    '☢': 'T',
    '☣': 'U',
    '★': 'V',
    '☆': 'W',
    '✰': 'X',
    '✪': 'Y',
    '♕': 'Z'
}


def encoder(word):
  word_length = len(word)
  word_split = []
  word_split[:0] = word
  random_number_list = []

  for _ in range(word_length):
    num = randint(0, word_length-1)
    while num in random_number_list:
      num = randint(0, word_length-1)
    random_number_list.append(num)
      
  for j in random_number_list:
    word_split.append(word_split[random_number_list[j]])
    word_split.remove(word_split[random_number_list[j]])

  encoded_message = []
  for char in word_split:
          encoded_message.append(CIPHER[char.upper()])

  word = "".join(encoded_message)
  return word

def decoder(word):
  word_length = len(word)
  word_split = []
  word_split[:0] = word
  random_number_list = []

  for _ in range(word_length):
    num = randint(0, word_length-1)
    while num in random_number_list:
      num = randint(0, word_length-1)
    random_number_list.append(num)
      
  for j in random_number_list:
    word_split.append(word_split[random_number_list[j]])
    word_split.remove(word_split[random_number_list[j]])

  decoded_message = []
  for char in word_split:
          decoded_message.append(DECIPHER[char.upper()])

  word = "".join(decoded_message)
  return word

def choice():
  choice = (input("Decode a message or encode a message? (D/E)")).upper()
  valid_answers = ['D','E']
  while choice not in valid_answers:
    choice = (input("Do you want to decode a message or encode a message? (D/E)")).upper()
  
  if choice == 'D':
    function_to_be_executed = decoder
  else:
    function_to_be_executed = encoder
  return function_to_be_executed 

def main():
  executable_function = choice()
  user_input = input("Enter a sentence: ")
  words = user_input.split(' ')
  for word in range(len(words)):
    words[word] = executable_function(words[word])
  final_message = " ".join(words)
  print(final_message)

main()
