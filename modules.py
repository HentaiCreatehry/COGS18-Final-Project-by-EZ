def better_input(phrase):
    """
    Process user input to lowercase letters only, remove special characters.

    Parameter:
    phrase: String
    the phrase that user inputs, which may contain upper case letters, special characters and other weird stuff.

    Return: 
    clean_string: String
    the cleaned phrase that could be used for next step processing.
    
    """
    clean_string = ""
    for char in phrase:
        # Check if character is a letter
        if char.isalpha(): 
            # Convert to lowercase
            clean_string += char.lower() 
            
    return clean_string



def reverse_next(phrase):
    """
    reverse all the letters replace each letter with next in alphabet
    and z becomes a.
    
    Only accepts strings with lowercase letters.

    Parameter: 
    phrase: String
    the string that user inputs

    Return: 
    encrypted: String
    the encrypted string
    
    """
    # Clean input
    phrase = better_input(phrase)
    # Reverse the string
    reversed_phrase = phrase[: : -1]
    encrypted = ""
    # Replace each letter with next in alphabet using dictionary
    next_letter_dict = {
        'a': 'b', 'b': 'c', 'c': 'd', 'd': 'e', 'e': 'f',
        'f': 'g', 'g': 'h', 'h': 'i', 'i': 'j', 'j': 'k',
        'k': 'l', 'l': 'm', 'm': 'n', 'n': 'o', 'o': 'p',
        'p': 'q', 'q': 'r', 'r': 's', 's': 't', 't': 'u',
        'u': 'v', 'v': 'w', 'w': 'x', 'x': 'y', 'y': 'z',
        'z': 'a'
    }
    
    encrypted = ""
    for char in reversed_phrase:
        encrypted += next_letter_dict[char]
    
    return encrypted



def reverse_pre(phrase):
    """
    Encrypt by reverse letters and replacing each letter with previous in alphabet
    a becomes z
    Only accepts strings with lowercase letters.

    Parameter:
    phrase: String
    the string that user inputs

    Return: 
    encrypted: String
    the encrypted string
    
    """
    # Clean input
    phrase = better_input(phrase)
    # Reverse the string
    reversed_phrase = phrase[::-1]
    encrypted = ""
    # Replace each letter with previous in alphabet using dictionary
    prev_letter_dict = {
        'a': 'z', 'b': 'a', 'c': 'b', 'd': 'c', 'e': 'd',
        'f': 'e', 'g': 'f', 'h': 'g', 'i': 'h', 'j': 'i',
        'k': 'j', 'l': 'k', 'm': 'l', 'n': 'm', 'o': 'n',
        'p': 'o', 'q': 'p', 'r': 'q', 's': 'r', 't': 's',
        'u': 't', 'v': 'u', 'w': 'v', 'x': 'w', 'y': 'x',
        'z': 'y'
    }
    
    encrypted = ""
    for char in reversed_phrase:
        encrypted += prev_letter_dict[char]
    
    return encrypted


def encrypter_select(phrase, selector):
    """
    help the user choose between two encrypting methods.
    
    Parameters: strings
    phrase: the phrase that the user want to encrypt.
    selector: could be either 'Next' or 'previous' methods

    Return: String
    Output: a string which is the encrypted phrase that used the method selected.
    
    """
    if selector == "next":
        output = reverse_next(phrase)
    elif selector == "previous":
        output = reverse_pre(phrase)
    else:
        output = " Choose between 'next' or 'previous'."
    return output
        
        
        
    


        
        