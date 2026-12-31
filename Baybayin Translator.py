print("")
print("Eng2 MS2+")
print("B17+ General Baybayin Translator: Python Edition | Joaquin Palomares")

filipinoText = str(input("Enter Filipino Text: ")).lower()
baybayinText = ""

def baybayinConvert(letter):
    #Note: ng is excluded due to special detection
    baybayinDictionary = {
        'a':'ᜀ',
        'b':'ᜊ',
        'k':'ᜃ',
        'd':'ᜇ',
        'e':'ᜁ',
        'g':"ᜄ",
        'h':'ᜑ',
        'i':'ᜁ',
        'l':'ᜎ',
        'm':'ᜋ',
        'n':'ᜈ',
        'o':'3',
        'p':'ᜉ',
        'r':'ᜇ',
        's':'ᜐ',
        't':'ᜆ',
        'u':'3',
        'w':'ᜏ',
        'y':'ᜌ',
    }
    return str(baybayinDictionary[letter])

vowelsList = ['a','e','i','o','u']

try:
    exclusion = False #Boolean exclusion variable for non-Baybayin compatible words
    currentCharIndex = 0
    while (currentCharIndex != len(filipinoText)):

        if (filipinoText[currentCharIndex] == ' '):
            baybayinText += ' '
            currentCharIndex += 1

        elif (filipinoText[currentCharIndex] == '.' or filipinoText[currentCharIndex] == '?' or filipinoText[currentCharIndex] == '!'):
            baybayinText += '᜶'
            break

        elif (filipinoText[currentCharIndex] == ','):
            baybayinText += '᜵'
            currentCharIndex += 2

        if (filipinoText[currentCharIndex] == '['):
            exclusion = True

        if (exclusion == False):
            # checking ng conditions
            if (filipinoText[currentCharIndex] == 'n' and filipinoText[currentCharIndex + 1] == 'g'):

                if (filipinoText[currentCharIndex - 1] == ' ' and filipinoText[currentCharIndex + 2] == ' '):
                    baybayinText += "ᜈᜅ"
                else:
                    baybayinText += 'ᜅ'
                currentCharIndex += 1

            else:
                baybayinText += baybayinConvert(filipinoText[currentCharIndex])

            if (filipinoText[currentCharIndex] not in vowelsList):

                nextChar = filipinoText[currentCharIndex + 1]
                if (nextChar in vowelsList):
                    if (nextChar == 'e' or nextChar == 'i'):
                        baybayinText += 'ᜒ'
                    elif (nextChar == 'o' or nextChar == 'u'):
                        baybayinText += 'ᜓ'
                    else:
                        pass
                    currentCharIndex += 2
                    
                elif (nextChar not in vowelsList):
                    baybayinText += '᜔'
                    currentCharIndex += 1

                else:
                    pass

            elif (filipinoText[currentCharIndex] in vowelsList):
                currentCharIndex += 1

        else:
            baybayinText += filipinoText[currentCharIndex]
    
            if (filipinoText[currentCharIndex] == ']'):
                exclusion = False

            currentCharIndex += 1
except:
    baybayinText = "An error occured during the translation process."

print(f"Baybayin Text: {baybayinText}")
print("")