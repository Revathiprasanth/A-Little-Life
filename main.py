#Intro
print("Greetings!\nYou must be the new intern. We have no time for introduction!\nHere is your first assignment :")
print("\n--------------------\n   ASSIGNMENT # 1    \n--------------------\n")
print("a)Ok!\nb)But I have questions!\nc)Nuh\n")

def intro():
    option=input("Enter your choice : ")
    ans=option.lower()
    try:
        if ans == "a":
            print('Thats the spirt! Lets begin')
            #game()
            do=False
        elif ans == "b":
            print('Later , we have a job to do!')
            #game()
            do=False
        elif ans == "c":
            print('........')
            print('WHAT YOU MEAN NUH?! You are doing this whether you like it or not!')
            #game()
            do=False
        else:
            raise Exception
    except:
        print('....what?\nI shall ignore that and give you another chance')
        intro()
intro()