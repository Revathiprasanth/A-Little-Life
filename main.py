#Intro
print("Greetings!\nYou must be the new intern. We have no time for introduction!\nHere is your first assignment :")
print("\n--------------------\n   ASSIGNMENT # 1    \n--------------------\n")
print("a)Ok!\nb)But I have questions!\nc)Nuh\n")

def intro():
    option=input("Enter your choice : ")
    ans=option.lower()
    try:
        if ans == "a":
            print('Thats the spirt! Lets begin\n')
            game()
            do=False
        elif ans == "b":
            print('Later , we have a job to do!\n')
            game()
            do=False
        elif ans == "c":
            print('........')
            print('WHAT YOU MEAN NUH?! You are doing this whether you like it or not!\n')
            game()
            do=False
        else:
            raise Exception
    except:
        print('....what?\nI shall ignore that and give you another chance')
        intro()
health=0
joy=0
cat=0
alien=0
def go_out_1():
    global cat,alien
    print('A bright and sunny day.The house look out to a garden. Newspaper near the rocking chair')
    def stuff_to_do():
        st=0
        print('a)Read the newspaper\nb)do some gardening\n')
        do=True
        while do:
            opt=input('Enter option a or b : ')
            ans=opt.lower()
            if ans=='a':
                print('The daily news\nIts filled with uninteresting mortal news\n')
                do=True
                while do:
                    opt=input('Should you continue?(y/n) : ')
                    ans=opt.lower()
                    if ans=='y':
                        print('You let it be, after all the old man seems to enjoy it.You look around the house.Its small , you notice a ladder to the rooftop. Looks perfect for some stargazing')
                        joy+=1
                        do=False
                    elif ans == 'n':
                        print('You made the wind blow , making it hard to read the paper')
                        stuff_to_do()
                    else:
                        print('Its y or n')
                        do=True
                st=1
                do=False
            elif ans=='b':
                print('The garden is filled with overgrown plants and weeds.This will take some time\n')
                do=True
                while do:
                    opt=input('Should you continue?(y/n) : ')
                    ans=opt.lower()
                    if ans == 'y':
                        print('Well it will be worth it. its always good to have fresh vegtables and fruits.You help the old man with clearing the garden')
                        joy+=1
                        do=False
                    elif ans == 'n':
                        print('This is too much work')
                        stuff_to_do()
                    else:
                        print('WHy?')
                        do=True
                st=2
                do=False
            else:
                print('???????')
                do=True
        return st
    x=stuff_to_do()
    print('Its almost time for lunch. You might have some time left tho')
    don=True
    while don:
        opt=input('Should you do something else (y/n) : ')
        ans=opt.lower()
        if ans == 'y':
            print('a)Read the newspaper\nb)do some gardening')
            op=input('Enter the option a or b : ')
            ans=op.lower()
            if ans == 'a':
                if x == 1:
                    print('There isnt anything left to read')
                    continue
                elif x==2:
                    


                    





def day_1():
    global health,joy
    print('------------------------------------------------------------------------------\n')
    print('Health : ⬛⬛⬛⬛⬛\nJoy :\n')
    print("Ah! There is your subject 'You see a old man sleeping'\nYour job is to help him move on , good luck!\n")
    print("'......Well thats vague. Lets wake him up for a start'\n'The old man looks confused after woken up'")
    print("'Lets help him with his day , What to do first\n'")
    print('a)Explore the house\nb)Go outside')
    do=True
    while do:
        op=input('Enter option a or b : ')
        ans=op.lower()
        if ans == 'a':
            print("'The house looks old but cozy'\n'On the table you notice a packet of medince : one to take after breakfast and other after dinner'")
            print('a)Eat breakfast and take the medince\nb)Take medince')
            don=True
            while don:
                opt=input('Enter option a or b : ')
                ans=opt.lower()
                if ans == 'a':
                    print("\n'The old man looks better after having some food.You help him get ready for day'")
                    health+=1
                    go_out_1()
                elif ans == 'b':
                    print("\n'You are not sure if this was a good idea, well too late now . You help the old man get ready for the day'")
                    go_out_1()
                else:
                    print('You are confusing')
                    don=True
        elif ans == 'b':
            go_out_1()
        else:
            print('sigh')
            do=True

def game():
    day_1()
intro()