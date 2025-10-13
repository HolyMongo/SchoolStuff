def smallestValue(element):
    smallest = element[0]
    for num in range(len(element)):
        smallest = element[num] if element[num] - smallest < 0 else smallest
    return smallest

def isPrime(num):
    if num < 2:
        return False
    for divider in range(2, int(num**(1/2))):
        if not num % divider == 0:
            return False
    return True

print(isPrime(110))





#-------------------------------------------------------------------------------------------------------

depths = []
def check_depth_rec(tree: list, currentDepth) -> int:
    currentDepth += 1
    if type(tree) == list:
        if len(tree) <= 0:
            depths.append(currentDepth)
            return 0
        for branch in tree:
            check_depth_rec(branch, currentDepth)
    if len(depths) >= 1:
        return max(depths)
    else:
        return 0    


print(check_depth_rec([[[[]]]], 0))
depths = []
print(check_depth_rec([1], 0))
    

#----------------------------------------------------------------------------------------------

word = "Super Salse"

print(word.upper())
