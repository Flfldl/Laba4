with open("input.txt","r") as f:
    with open("output.txt","w") as g:
        text = f.readlines()
        for i in text:
            if i[0] == 'A' or i[0] =='a':
                g.write(i)
            else:
                continue