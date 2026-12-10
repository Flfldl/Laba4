with open("input.txt","r") as f:
    with open("output.txt","w") as g:
        text = f.readlines()
        for i in text:
            if len(i.rstrip('\n')) > 20:
                g.write(i)