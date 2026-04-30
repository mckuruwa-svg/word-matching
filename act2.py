def mw(ws):
    ctr = 0
    lst = []
    for w in ws:
        if len(w) > 1 and w[0] == w[-1]:
            ctr += 1
            lst.append(w)
    print("List of words with the same first and last letter\n",lst)
    return ctr
c = mw(['abc', 'cfc' ,'aba', '1221'])
print("Numbers of word having first and last character same \n", c)