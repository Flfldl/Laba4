with open('input.txt', 'r') as f:
    with open('output.txt', 'w') as g:
        try:
            text1 = int(f.readline())
            text = f.readlines()
            a = len(text)
            if text1 == a:
                g.write('YES')
            else:
                g.write('NO')
        except ValueError:
            g.write('ERROR')