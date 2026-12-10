with open("input.txt") as f:
     text = f.readlines()
with open('input.txt', 'w') as g:
        for i in text:
            if i == '100':
                continue
            g.write(i)