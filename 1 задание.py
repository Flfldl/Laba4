with open('input.txt', 'r') as f:
    with open('output.txt', 'w') as g:
        text = f.read()
        text = text.upper()
        g.write(text)