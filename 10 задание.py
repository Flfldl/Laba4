with open("input.txt", "r") as f:
    date = f.readline().split('.')
    n = int(f.readline())
    text = f.readlines()
    with open("output.txt", "w") as g:
        day = int(date[0])
        month = int(date[1])
        months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        a = day
        for i in range(month - 1):
            a += months[i]
        for i in text:
            b = i.split()
            number = b[0]
            date2 = b[1].split('.')

            day2 = int(date2[0])
            month2 = int(date2[1])

            a1 = day2

            for j in range(month2 - 1):
                a1 += months[j]

            if a - a1 > 3:
                g.write(number + '\n')
