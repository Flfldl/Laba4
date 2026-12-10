with open('input.txt', 'r') as f:
    with open('output.txt', 'w') as g:
        text = f.readlines()
        m1 = 0
        m2 = 0
        m3 = 0
        m4 = 0
        m5 = 0
        m6 = 0
        m7 = 0
        m8 = 0
        m9 = 0
        m10 = 0
        m11 = 0
        m12 = 0
        for i in range(0, 365):
            if 0 <= i <= 30:
                m1 += int(text[i])
            elif 31 <= i <= 58:
                m2 += int(text[i])
            elif 59 <= i <= 89:
                m3 += int(text[i])
            elif 90 <= i <= 119:
                m4 += int(text[i])
            elif 120 <= i <= 150:
                m5 += int(text[i])
            elif 151 <= i <= 180:
                m6 += int(text[i])
            elif 181 <= i <= 211:
                m7 += int(text[i])
            elif 212 <= i <= 242:
                m8 += int(text[i])
            elif 243 <= i <= 272:
                m9 += int(text[i])
            elif 273 <= i <= 303:
                m10 += int(text[i])
            elif 304 <= i <= 333:
                m11 += int(text[i])
            elif 334 <= i <= 364:
                m12 += int(text[i])

        g.write(str(m1 / 31) + '\n')
        g.write(str(m2 / 28) + '\n')
        g.write(str(m3 / 31) + '\n')
        g.write(str(m4 / 30) + '\n')
        g.write(str(m5 / 31) + '\n')
        g.write(str(m6 / 30) + '\n')
        g.write(str(m7 / 31) + '\n')
        g.write(str(m8 / 31) + '\n')
        g.write(str(m9 / 30) + '\n')
        g.write(str(m10 / 31) + '\n')
        g.write(str(m11 / 30) + '\n')
        g.write(str(m12 / 31) + '\n')




