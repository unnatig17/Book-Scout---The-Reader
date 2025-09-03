import mysql.connector

def showdata():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()
    type=int(input('Enter 1 for Academic or 2 for Non-Academic- '))
    if type==1:
        sql="select bookn as 'Book Name', authorn as 'Author Name', sub as 'Subject', class as 'Class' from Academic;"
    elif type==2:
        sql="select bookn as 'Book Name', authorn as 'Author Name', genre as 'Genre', also_inc as 'Also Includes' from Nacademic;"
    else:
        print("Enter either 1 or 2!")
        
    mycr.execute(sql)
    myresult=mycr.fetchall()
    for row in myresult:
        print(row)
    mydb.commit()
    mydb.close()

def fetchabook():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()
    cl=int(input('Class(from 9-12)- '))
    if cl==9 or cl==10:
        print("Avaialable subjects are:-\nEnglish\nHindi\nMaths\nChemistry\nPhysics\nBiology\nSocial Science")
        sb=input("Enter Subject Name- ")
    elif cl==11 or cl==12:
        print("Avaialable subjects are:-\nEnglish\nMaths\nChemistry\nPhysics\nBiology\nAccountancy\nEconomics\nBusiness Studies")
        sb=input("Enter Subject Name- ")
    else:
        print("Invalid choice! Enter between 9 to 12 only! ")

    tpl=(cl,sb)

    sql="select bookn as 'Book Name', authorn as 'Author Name', sub as 'Subject', class as 'Class' from Academic where class= %s and sub= %s;" 
    f=mycr.execute(sql,tpl)
    rows=mycr.fetchall()
    print(rows)
    mydb.close()

def fetchnabook():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()
    
    print("Ok here we will have a small quiz with you!")
    print("So, lets understand how to play.\nWe will ask you a question and the question may have other answers but we have some famous ones.")
    print("And you have to choose the option. Remember! Only option number to be chosen not the whole one.\n SO... LETS START!\n\n")

    print("Q1. Which Movie you like THE MOST?")
    print("1. Conjuring movie series\n2. After movie series\n3. Enola Homes or Sherlock Homes\n4. A Thursday\n5. Interstellar\n6. The School for Good & Evil\n7. Panipat")
    c1=int(input("Enter your choice(Number only!)- \n"))
    print("Great! Now next question...\n\n")

    print("Q2. Which Series you like THE MOST?")
    print("1. The Walking Dead\n2. Emily in Paris\n3. Wednesday\n4. Money Heist\n5. Manifest\n6. The Vampire Diaries\n7. Versailles")
    c2=int(input("Enter your choice(Number only!)- \n"))
    print("Nice Choice! Now next...\n\n")

    print("Q3. Which is your favourite Cartoon?")
    print("1. Courage the Cowardly Dog\n2. Barbie Series\n3. Scooby Doo\n4. Dragon Ball Z\n5. Gravity Falls\n6. Sofia\n7. Lord Krishna")
    c3=int(input("Enter your choice(Number only!)- \n"))
    print("I like it too ;) Now next...\n\n")

    print("Q3. Which was your favourite Chilhood Game?")
    print("1. Haunted House\n2. Family House(Ghar-Ghar)\n3. Treasure Hunt\n4. Playing Cards or Board Games\n5. \n6. Indoor Obstacles\n7. Chess or Chauser")
    c4=int(input("Enter your choice(Number only!)- \n"))
    print("This made me hit a great nostalgia!\n")
    print("So, based on your choices here's what we would recommend you to read!\n\n")
    
    if c1==1 or c2==1 or c3==1 or c4==1:
        sql1="select bookn as 'Book Name', authorn as 'Author Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='HORROR';"
        f1=mycr.execute(sql1)
        rows1=mycr.fetchall()
        for i in rows1:
            for j in i:
                print(j,end='\n')
            print()

    if c1==2 or c2==2 or c3==2 or c4==2:
        sql2="select bookn as 'Book Name', authorn as 'Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='ROMANCE';"
        f2=mycr.execute(sql2)
        rows2=mycr.fetchall()
        for i in rows2:
            for j in i:
                print(j, end='\n')
            print()


    if c1==3 or c2==3 or c3==3 or c4==3:
        sql3="select bookn as 'Book Name', authorn as 'Author Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='MYSTERY';"
        f3=mycr.execute(sql3)
        rows3=mycr.fetchall()
        for i in rows3:
            for j in i:
                print(j,end='\n')
            print()

    if c1==4 or c2==4 or c3==4 or c4==4:
        sql4="select bookn as 'Book Name', authorn as 'Author Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='THRILLER';"
        f4=mycr.execute(sql4)
        rows4=mycr.fetchall()
        for i in rows4:
            for j in i:
                print(j,end='\n')
            print()

    if c1==5 or c2==5 or c3==5 or c4==5:
        sql5="select bookn as 'Book Name', authorn as 'Author Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='SCI-FI';"
        f5=mycr.execute(sql5)
        rows5=mycr.fetchall()
        for i in rows5:
            for j in i:
                print(j,end='\n')
            print()

    if c1==6 or c2==6 or c3==6 or c4==6:
        sql6="select bookn as 'Book Name', authorn as 'Author Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='FANTASY';"
        f6=mycr.execute(sql6)
        rows6=mycr.fetchall()
        for i in rows6:
            for j in i:
                print(j,end='\n')
            print()

    if c1==7 or c2==7 or c3==7 or c4==7:
        sql7="select bookn as 'Book Name', authorn as 'Author Name', des as 'Description', genre as 'Genre', also_inc as 'Also Includes' from Nacademic where genre='HISTORY';"
        f7=mycr.execute(sql7)
        rows7=mycr.fetchall()
        for i in rows7:
            for j in i:
                print(j,end='\n')
            print()

    mydb.close()
    
def add():
    mydb=mysql.connector.connect(host='localhost',user='root',password='1234',database='elibrary')
    mycr=mydb.cursor()

    type=int(input("Enter:\n 1 to add data in Academic section\n 2 to add data in Non-Academic section"))
    if type==2:
        book=input("Enter Book name- ")
        author=input("Enter author Name- ")
        genre=input("Enter Genre types- ")
        des=input("Enter description- ")
        add=input("Enter Additional- ")
        record=(book, author, genre, des, add)
        sql='insert into Nacademic values(%s, %s, %s, %s, %s);'
    
    elif type==1:
        id=input("Enter Book I'd- ")
        book=input("Enter Book name- ")
        author=input("Enter author Name- ")
        sub=input("Enter Subject- ")
        clas=input("Enter Class- ")
        record=(id, book, author, sub, clas)
        sql='insert into academic values(%s, %s, %s, %s, %s);'
    
    else:
        print("Enter either 1 or 2!")
    mycr.execute(sql, record)
    mydb.commit()
    mydb.close()
    
def useradd():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()
    record=(user,fd)
    sql='insert into User(usern,feedback) values(%s,%s);'
    mycr.execute(sql, record)
    mydb.commit()
    mydb.close()

def viewuser():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()
    sql="select usern as 'User Name', feedback as 'Feedback' from User;"
    mycr.execute(sql)
    view=mycr.fetchall()
    for i in view:
            for j in i:
                print(j)
            print()
    mydb.close()


print("WELCOME TO BOOK SCOUT-Let's make you a READING LIST!\nUse Sentence Case please\n")
user=input("PLease enter your name- ")

ch=0
while ch!=6:

    print("\n\n* * * * * * * * * * * * MENU * * * * * * * * * * * * *")
    print("*                                                    *")
    print("* 1. View All Books.                                 *")
    print("*                                                    *")
    print("* 2. Recommendation for Academic Books.              *")
    print("*                                                    *")
    print("* 3. Recommendation for Non-Academic Books.          *")
    print("*                                                    *")
    print("* 4. Add Books.                                      *")
    print("*                                                    *")
    print("* 5. View Users.                                     *")
    print("*                                                    *")
    print("* 6. Exit.                                           *")
    print("*                                                    *")
    print("* * * * * * * * * * * * ** * * * * * * * * * * * * * *")
    print("Choose the numbers assigned to the options!")
    
    ch=int(input("Enter your choice between 1-6\n~>"))

    if ch==1:
        showdata()
    elif ch==2:
        fetchabook()
    elif ch==3:
        fetchnabook()
    elif ch==4:
        add()
    elif ch==5:
        viewuser()
    elif ch==6:
        print("Program Exiting...\nDo not forget to give Feedback:)")
        fd=input("Feedback(Max limit 100 characters)- ")
        useradd()
        print("THANK YOU!\nHAVE A NICE DAY AHEAD!")
    else:
        print("Invalid Insertion. Please enter between 1-6 only!")























