lawn = []

def crate_lawn(x, y):
    for i in range(y):
        print(i)
        lawn.append([])
        for h in range(x):
            lawn[i].append(True)

uncut = []
def find_Uncut():
    for i in range(len(lawn)):
        for h in range(len(lawn[i])):
            if not lawn[i][h]:
                uncut.append((h, i))


       
crate_lawn(2, 6)
find_Uncut()

print(uncut)



#-------------------------------------------------------------------------------------------------------------------


def palindrom(word):
    if len(word) % 2 == 0:
        for i in range(len(word) / 2): #alternativt //. lite snyggare, lite bättre
            if word[i] != word[-i]:
                return False
        return True
    else:
         for i in range((len(word) - 1) / 2):
            if word[i] != word[-i]:
                return False
         return True
        
def palindrom_rekursiv(word):
    if len(word) <= 1:
        return True
    if word[0] == word[-1]:
        palindrom_rekursiv(word[1:-1])
    else:
        return False
    
print(palindrom_rekursiv("ababa"))

def palindrom_(word):
    if word == word[::-1]:
        return True
    return False


print(palindrom_("abbaa"))