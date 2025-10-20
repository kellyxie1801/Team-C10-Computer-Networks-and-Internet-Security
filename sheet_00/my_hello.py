try: 
    name = input().strip()
    name = name.strip()
    if not name:
        print("Hello stranger!")
    else:
        print("Hello " + name + "!")
except:
    print("Hello stranger!")
