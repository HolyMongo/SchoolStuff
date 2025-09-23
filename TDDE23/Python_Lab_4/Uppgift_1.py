def split_rec(word):
    results = ""
    for i in word:
        if i.islower() and str(i).isalpha() or i == "_" or i == ".":
            results += i
    return results

def split_it(word):
    results = ""
    for i in word:
        if i.isupper() and str(i).isalpha() or i == " " or i == "|":
            results += i
    return results

print(split_rec("fTlH-yE((g 48aQnUdI#5eC_K§b 29äB>cRkO7-aW-0sN#i 0>nFeOrX=!_ =!sJöUkM1aP(>_Sh wOiV,lE4aR3_ pTåH_Em jLuA§kZ`aY>_ @tDuO5vGo$r1"))
print(split_it("fTlH-yE((g 48aQnUdI#5eC_K§b 29äB>cRkO7-aW-0sN#i 0>nFeOrX=!_ =!sJöUkM1aP(>_Sh wOiV,lE4aR3_ pTåH_Em jLuA§kZ`aY>_ @tDuO5vGo$r1"))