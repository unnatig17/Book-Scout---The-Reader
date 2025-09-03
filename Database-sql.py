import mysql.connector

#creating database
def createdb():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234')
    mycr=mydb.cursor()
    mycr.execute("Create database if not exists elibrary;")
    print('Database Created')
    mydb.close()
#createdb()

#creating table for academic books
def abooks():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    myc=mydb.cursor()
    sql="create table if not exists Academic (bookid int, bookn varchar(150), authorn varchar(100), sub varchar(20), class int);" 
    myc.execute(sql)
    print('Table Created')
    mydb.close()
#abooks()

#adding or showing data of academic books' table
def addintoabooks():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()

#demo data    
    addx='''insert into Academic values (001, "Mathematics for Class 9","RD Sharma","Maths",9),
(002, "A Textbook of Mathematics for Class 9","Ratna Sagar","Maths",9),
(003, "Physics Class 9","Lakhmir Singh and Manjit Kaur","Physics",9),
(004, "Physics Class 9","Oswal Publications","Physics",9),
(005, "Chemistry Class 9","Lakhmir Singh and Manjit Kaur","Chemistry ",9),
(006, "Chemistry Class 9","Oswal Publications","Chemistry ",9),
(007, "Biology class 9","Lakhmir Singh and Manjit Kaur","Biology",9),
(008, "Biology class 9","Oswal Publications","Biology",9),
(009, "Social Science Question Bank","Oswal Publications","Social Science",9),
(010, "Super Refresher Social Science","MBD Group","Social Science",9),
(011, "Complete Course for Class 9 Hindi","Oswal Publications","Hindi",9),
(012, "Class 9 Hindi Question Bank","Oswal Publications","Hindi",9),
(013, "CBSE Chapter Wise/Topic Wise Question Bank","Oswal Publications","English",11),
(014, "Senior Secondary School Mathematics: For Class 11","RS Agarwal","Math",11),
(015, "Mathematics for Class 11","RD Sharma","Math",11),
(016, "Concepts of Physics","HC Verma","Physics",11),
(017, "ABC of Chemistry","Modern Publications","Chemistry",11),
(018, "ABC of Biology","Modern Publications","Biology",11),
(020, "Senior Secondary School Mathematics: For Class 11","RS Agarwal","Math",12),
(021, "Mathematics for Class 11","RD Sharma","Math",12),
(022, "Concepts of Physics","HC Verma","Physics",12),
(023, "ABC of Chemistry","Modern Publications","Chemistry",12),
(024, "ABC of Biology","Modern Publications","Biology",12),
(025, "Mathematics for Class 10","R D Sharma","Maths",10),
(026, "Secondary School Mathematics for Class 10","RS Aggarwal","Maths",10),
(027, "Principles of Physics","SChands Book, NK Chowdhry","Physics",10),
(028, "Fundamentals of Physics","Pradeep Publication","Physics",10),
(029, "Science for 10th Class:Biology","Lakhmir Singh and Manjit Kaur","Biology",10),
(030, "All in One","Arihant","Maths",9),
(031, "All in One","Arihant","Maths",10),
(032, "All in One","Arihant","Maths",11),
(033, "All in One","Arihant","Maths",12),
(034, "All in One","Arihant","English",12),
(035, "All in One","Arihant","Physics",12),
(036, "All in One","Arihant","Chemistry",12),
(037, "All in One","Arihant","Hindi",12),
(038, "All in One","Arihant","Biology",12),
(039, "Science for 10th Class: Chemistry ","Lakhmir Singh and Manjit Kaur","Chemistry",10),
(040, "Science for 10th Class: Physics ","Lakhmir Singh and Manjit Kaur","Physics",10),
(041, "All in One Social Science CBSE Class 10","Arihant","Social Science",10),
(042, "Golden Guide for Social Science","Sudha Rastogi, S.A. Siddiqui, J.P. Singhal & Dr Gulshan Rai","Social Science",10),
(043, "S Chand for Social Science"," N.K Chowdhry","Social Science",10),
(044, "Xam Idea for Social Science ","Editorial Board ","Social Science",10),
(045, "English Communicative"," Oswaal School Books","English",10),
(046, "CBSE All in One English Language & Literature Class 10 ","Arihant","English",10),
(047, "High School English Grammar and Composition Book ","Wren and Martin ","English",10),
(048, "Xam Idea Complete Course English","VK Global","English",10),
(049, "Double Entry Book Keeping","T. S. Grewal","Accountancy",11),
(047, "Business Studies Class 11","Poonam Gandhi","Business Studies",11),
(048, "Introductory Micro Economic","TR Jain and VK Ohri","Economics",11),
(049, "Statistics for Economics","TR Jain and VK Ohri","Economics",11),
(050, "Mathematics for Class 11","R.D. Sharma","Maths",11),
(051, "Part A Double Entry Book Keeping","TS Grewal","Accountancy",12),
(052, "Part B Analysis of Financial Statements","TS Grewal","Accountancy",12),
(053, "Introductory Macro Economics for Class 12 (Examination 2020-21)","Sandeep Garg","Economics",12),
(054, "Introductory Micro Economics Class 12 CBSE (2020-21 Session)","TR Jain and VK Ohri","Economics",12),
(055, "Business Studies for Class 12 Paperback","Subhash Dey","Business Studies",12),
(056, "Case Studies Mentor in Business Studies Class 12","Alka Dhawan","Business Studies",12),
(057, "ABDs Bulls Eye Business Studies Case Studies-Case Studies-Class 12","Neeru Sethi","Business Studies",12),
(058, "Business Studies Class 12","Gandhi Poonam","Business Studies",12),
(059, "History Class 12 CBSE (2020-21)","Full Marks","History",12),
(060, "Satish Geography For Class 12th CBSE Ten Years For Session 2020","Satish","Geography",12),
(061, "MBD Class 12 Political Science","V.K Puri","Political Science",12),
(062, "15 Sample Question Political Science Class 12th Cbse 2019-2020","Arihant","Sociology",12),
(063, "NCERT Solutions-Economics for Class 11","Anubhuti Dwivedi","Economics",11),
(064, "NCERT Solutions - English Core for Class 11th","Beena Chaturvedi","English",11),
(065, "History Class 11 CBSE (2020-21)","Team of Experience Author","History",11),
(066, "Themes in World History for Class 11 - CBSE - Examination 2020-2021","Raghunath Rai","History",11),
(067, "Psychology (Low Price Edition)","Pearson","Psycology",11),
(068, "Oswaal CBSE Question Bank Class 11 Geography (Reduced Syllabus) for 2021 exam","Oswaal Editorial board","Geography",11);'''
    
    sql="select * from academic;"
    myresult=mycr.execute(sql)
    data=mycr.fetchall()

    if len(data)==0:
        mycr.execute(addx)

    print("Data Added!")
    mydb.commit()
#addintoabooks()

#creating table for non-academic book
def nabooks():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()
    s1="create table if not exists Nacademic (bookn varchar(100), authorn varchar(50), genre varchar(50), des varchar(10000), also_inc varchar(75));" 
    mycr.execute(s1)
    print("Table Created")
    mydb.close()
#nabooks()

#adding data to non academic books' table
def dataadd():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    mycr=mydb.cursor()

    book=input("Enter Book name- ")
    author=input("Enter author Name- ")
    genre=input("Enter Genre types- ")
    des=input("Enter description- ")
    add=input("Enter Additional- ")
    
    record=(book, author, genre, des, add)
    sql='insert into academic values(%s, %s, %s, %s, %s);'
    mycr.execute(sql, record)
    mydb.commit()
    mydb.close()
ch=1
while ch!=0:
    #dataadd()
    ch=int(input('Enter 0 to Exit, Any other number to continue-'))

#creating table to store user's data
def usertable():
    mydb=mysql.connector.connect(host='localhost', user='root', password='1234', database='elibrary')
    myc=mydb.cursor()
    sql="create table if not exists User (sno int, usern varchar(20), feedback varchar(1000));" 
    myc.execute(sql)
    print('Table Created')
    mydb.close()
#usertable()
