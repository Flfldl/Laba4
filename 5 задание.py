with open('input.txt', 'r') as f:
    with open('output.txt', 'w') as g:
        try:
            a = int(f.readline())
            b = int(f.readline())
            c = int(f.readline())
            i = a / b + c
            g.write(str(i))
        except ZeroDivisionError:
            g.write('division by 0')
        except ValueError:
            g.write('data error')
