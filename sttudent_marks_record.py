main = {
    "S1" : 85,
    "S2" : 86,
    "S3" : 87,
    "S4":88,
    "S5":89
 }

print("1. add a student\n2. veiw record\n3. search student\n4. update marks\n5. exit")
print("6.delete student entry")
print("7.highest marks finder")

a= 2
while(a!= 1):
    p = int(input("enter: "))
    if(p==1):
        name= str(input("enter name:"))
        marks= int(input("enter marks:"))
        main.update({name : marks})
    if(p==2):
        print(main)
    if(p==3):
        search = str(input("enter name to search:"))
        t= search in main
        if( t== True):
            print(main.get(search))
        else:
            print("student not found")
    if(p==4):
        updt = str(input("enter name:"))
        nm = int(input("enter new marks:"))
        l= updt in main
        if( l == True):
           main.update({updt : nm})
        else:
            print("student not found")
    if(p==5):
        print("exited successfully")
        break
    if(p==6):
        m = str(input("enter student name to delete entry"))
        t = m in main
        if( t == True):
            main.pop(m)
        else:
            print("student not found")
    if(p==7):
        p = main.values()
        marks2 =list(p)
        
        marks2.sort()
        print("highest marks scored is", marks2[(len(main)-1)] )