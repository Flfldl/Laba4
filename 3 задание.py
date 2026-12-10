with open("input.txt","r") as f:
    with open("output.txt","w") as g:
        text = f.readlines()
        for i in text:
            g.write(i[0])