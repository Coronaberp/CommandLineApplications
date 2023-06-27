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

# NS function or smth
class national_service_validity:
    def __init__(self):
        self.name = input("Enter your name: ")
        self.gender = self.check_gender()
        self.age = self.check_int()
        self.deferment = self.validity_deferment()
    
    def validity_deferment(self):
        print("IDK will be counted as no deferment")
        deferment = (input("Do you have a valid deferment? (Y/N/IDK) ")).upper()
        valid_answers = ['Y','N','IDK']
        while deferment not in valid_answers:
            deferment = input("Do you have a valid deferment? (Y/N/IDK) ")
            deferment = deferment.upper()
        if deferment != 'Y':
            return False
        else:
            return True
        
    
    def check_gender(self):
        gender = input("Enter your gender (m/f/na): ")
        valid_genders = ['m', 'f', 'na']
        while gender.lower() not in valid_genders:
            gender = input("Please enter a valid gender (m/f/na): ")
            gender = gender.lower()
        return gender
    
    def check_int(self):
        age = "Enter your age (1 to 100): "
        valid_age_list = []
        for i in range(1,101):
            valid_age_list.append(str(i))
        while age not in valid_age_list:
            age = input("Please enter a valid age (1 to 100): ")
        return int(age)

    def ns_validation_function(self):
        gender = self.gender
        age = self.age
        if age < 17 or gender == 'f' or self.deferment is True:
            return False
        return True
    
    def main(self):
        name = self.name
        result = self.ns_validation_function()
        if result is False:
            print(f"{name}, you don't need to go NS")
        else:
            print(f"{name}, please enlist for NS or defer, because you're at enlistment age.")
