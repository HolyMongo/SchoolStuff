def testCount(seq):
    """
    testa olika cases.
    för varje case, kolla om vi får samma output i varje funktion
    om inte, returna Expected och actual
    annars gå vidare till nästa case

    Cases:'
    - tom
    - ett object
    - lista
    - lista i lista
    """

    expected = 0
    actual = 0

    if len(seq) == 0:
        actual = Count(seq)
        if not actual == 0:
            return "expected 0 but got " + str(seq)
    if len(seq) == 1 and isinstance(seq, list):
        return



def Count(seq):
    if not seq:
        return 0
    elif isinstance(seq[0], list):
        return Count(seq[0] + Count(seq[1:]))
    else:
        return 1 + Count(seq[1:])
    




def MakeFlatSortedList(seq):
    flatList = []

    if not seq:
        return flatList
    if isinstance(seq, int):
        return seq
    elif isinstance(seq, list) and len(seq) >= 2:
        flatList = MakeFlatSortedList(seq[0]) + MakeFlatSortedList(seq[1:])
        # flatList.append(MakeFlatSortedList(seq[0]))
        # flatList.append(MakeFlatSortedList(seq[1:]))

    return flatList.sort()



print(MakeFlatSortedList([3, [2, 1], 4, [6, [5]]]))