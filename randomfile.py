import LESSON6

place = LESSON6.pickLocation()
print("let us go to", place)


import re
word = 'Possibility'
m = re.findall('s', word)
print("Number of pattern in the word: ", len(m))
print("The result of the regex matching",m)

import re
str2 = "Hello #Raza!@#$%"
print(re.findall(r'\W', str2))
print("How many non alpha-numeric cxts", len(re.findall(r'\W', str2)))
