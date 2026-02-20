import random
import string

def generate_random_string(length):
    #letters =    'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'                                                    
      letters = re.compile(r'[a-zA-Z0-9]')
      return ''.join(random.choice(letters) for _ in range(length))

print("Random string of length 10:", generate_random_string(10))