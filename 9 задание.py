import os
os.mkdir('simple')
with open('input.txt', 'r') as f:
    with open('simple/output.txt', 'w') as g:
        text = f.readlines()
        a = len(text)
        for i in range(a):
            if i % 2 != 0:
                g.write(text[i])

