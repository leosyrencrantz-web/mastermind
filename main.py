import random




print("Datorn kommer att slumpa fram en kod på fyra siffror mellan 1 och 6\n Du ska försöka gissa denna kods siffror på max 12 drag\nEfter respektive gissning så kommer du få en respons:\nFör varje korrekt gissad siffra på korrekt plats i koden:X\nFör varje korrekt gissad siffra på fel plats i koden:O\nför dem siffror som inte finns med i koden ges ingen markering")

print("\n\nDu får välja mellan två svårighetsnivåer:\nLättare nivå: Alla siffror är garanterat olika\nSvårare nivå: Det kan finnas en upprepning av en eller flera siffror")
win_state = False
gissningar_list = []
feedback_list = []


while True:
    try:
        nivå = int(input("Ange önskad nivå: lättare (1), svårare (2) ->"))
        if nivå == 1 or nivå == 2 :
            break
        else :
            None
    except ValueError :
        pass

i = 0 
rand_num = []
if nivå == 1 :
    print("WEAK")
    while i < 4 :
        rand = random.randint(0,9)
        if rand in rand_num :
            continue
        else :
            rand_num.append(rand)
        i = i + 1

    



elif nivå == 2 :
    print("UR GONNA REGRET THIS :3")
    while i < 4 :
        rand = random.randint(0,9)
        rand_num.append(rand)
        i = i + 1

antal_omgångar = 12
antal_omgångar_körda = 0
while antal_omgångar_körda  < antal_omgångar and win_state == False :
    print(" ")
    print(f"omgång {antal_omgångar_körda + 1}" )
    while True :
        gissning = input("Ange gissning som följd av fyra siffror ->")
        
        if gissning == str("".join(str(x) for x in rand_num)) :
            print("Du har vunnit :D")
            win_state = True
            break

        elif gissning in gissningar_list :
            print("Du har redan gissar på den här")

        elif len(gissning) == 4 and gissning.isdigit() :
            break
        
        else :
            print("kom ihåg endast fyra styck ints")
            None
    
    gissningar_list.append(gissning)
    
    exakt_rätt = 0
    fel_plats = 0
    i = 0
    while i< 4 :
        if rand_num[i] == int(gissning[i]) :
            exakt_rätt = exakt_rätt + 1
        elif int(gissning[i]) in rand_num :
            fel_plats = fel_plats + 1
        else :
            None
        i = i + 1 
    
    
    feedback = f"{"X"*exakt_rätt}{"O"*fel_plats}"
    feedback_list.append(feedback)  

    print(f"{'DRAG#':<10}{'Drag':<15}{'Feedback':<30}")
    print("-"*33)
    for i in range(12, 0, -1):
        try:
            drag = gissningar_list[i-1]
        except IndexError:
            drag = ""

        try:
            feedback = feedback_list[i-1]
        except IndexError:
            feedback = ""

        print(f"{i:<10}{drag:<15}{feedback:<30}") 

    if win_state == False :
        while True :
            answ = input("vill du köra en gång till? y/n")
            if answ == "y" :
                break
            elif answ == "n" :
                win_state = True
                print("congrats you gave up ")
                break
            else :
                continue



    elif win_state == True :
        print("congrats du har vunnit :congrats du har vunnit :3")
    



   


    antal_omgångar_körda  = antal_omgångar_körda  + 1
