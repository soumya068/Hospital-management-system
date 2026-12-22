#===========================connectivity================================

import mysql.connector as mydbcon

mycon = mydbcon.connect(
    host="localhost",
    username="root",
    password="MYSQL_PASSWORD"
)

mycursor = mycon.cursor(buffered=True)


def hospi():
    mycursor.execute("create database if not exists hospital")
    mycursor.execute("use hospital")

    mycursor.execute(
        "create table if not exists user1(p_userid varchar(35) primary key,p_password varchar(20) not null)"
    )

    mycursor.execute(
        "create table if not exists user2(d_userid varchar(35) primary key,d_password varchar(20) not null)"
    )

    mycursor.execute(
        "create table if not exists doc(docNO int primary key,docname varchar(20) not null,speciality varchar(20) not null,d_userid varchar(20),foreign key(d_userid) references user2(d_userid))"
    )

    mycursor.execute(
        "create table if not exists patients(p_n0 bigint primary key,pname varchar(20) not null,sex varchar(6),DOA char(10),disease varchar(50),reports varchar(100),prescription varchar(100),appointedto int,foreign key(appointedto) references doc(docno),p_userid varchar(20),foreign key(p_userid) references user1(p_userid))"
    )

#===========================sign doc================================

def signdoc():
    print("Enter ur USER ID")
    Suser = input()

    print("Enter ur PASSWORD")
    Spass = input()

    query2 = "select * from user2 where d_userid='{}' and d_password='{}'".format(Suser, Spass)
    mycursor.execute(query2)
    rec = mycursor.fetchall()

    if rec == []:
        print("invalid id or password")

    elif rec != []:
        print("*" * 75, "user id and password VERIFIED", "*" * 75)
        side()


#===========================sign patient================================

def signp():
    print("Enter ur USER ID")
    global Suser
    Suser = input()

    print("Enter ur PASSWORD")
    Spass = input()

    query3 = "select * from user1 where p_userid='{}' and p_password='{}'".format(Suser, Spass)
    mycursor.execute(query3)
    rec = mycursor.fetchall()

    if rec == []:
        print("invalid id or password")

    elif rec != []:
        print("*" * 75, "user id and password VERIFIED", "*" * 75)
        sidep()
#===========================register DOC================================

def registerdoc():
    hospitalcode = "172300"

    hospicode = input(""" 
ENTER HOSPITAL CODE""")

    if hospicode.isdigit == False:
        print("\INVALID INPUT")
        close()

    elif hospicode == hospitalcode:
        print("\nNAME PLEASE")
        name = input()

        while True:
            pno = input("PHONE NO :")

            if len(pno) == 10 and pno.isdigit():
                pno = int(pno)
                break
            else:
                print("INVALID PHONE NO")
                pno = int(input("""1.EXIT
2.ENTER PHONE NO. AGAIN
"""))

            if pno == 1:
                close()

        print("enter ur email if plz")
        phone = str(pno)
        user = input()

        password = name + phone[-2:]

        query0 = "insert into user2(d_Userid,d_password)values('{}','{}')".format(user, password)

        mycursor.execute(query0)
        mycon.commit()

        print('user id provided to you is :       ', user)
        print('and ur password is:       ', password)
        print("=" * 184)
        print(" " * 70, "REGISTERED SUCCESSFULLY", " " * 50)
        print("=" * 184)

        signdoc()

    else:
        print("\n INVALID CODE")
        close()
#===========================registerPATIENT=============================#

def registerp():
    hospitalcode = "172300"

    hospicode = input("enter hospital code to register urself:      ")

    if hospicode.isdigit == False:
        print("\INVALID INPUT")
        close()

    elif hospicode == hospitalcode:
        print("name please")
        name = input()

        print("phone no plz")
        phone = input()

        print("enter ur email if plz")
        user = input()

        password = name + phone[-2:]

        print('''1. doc 2. pateint''')

        query1 = "insert into user1(p_Userid,p_password)values('{}','{}')".format(user, password)

        mycursor.execute(query1)
        mycon.commit()

        print('user id provided to you is : ', user)
        print('and ur password is: ', password)
        print("=" * 184)
        print(" " * 70, "YOUR ID IS NOW REGISTERED", " " * 50)
        print("=" * 184)

        print(" SUBMIT YOUR DETAILS")
        print("\n ENTER THE FOLLOWING PATIENT'S DETAILS")

        #pno=int(input("PHONE NO :"))
        #pname=input("NAME :")

        sex = input("GENDER :")
        doa = int(input("DATE OF APPOINTMENT :"))
        disease = input("enter patient's disease:  ")
        reports = input("REPORTS'S URL: ")
        prescription = input("PRESCRIPTION'S URL :")
        app = input("APPOINTED TO DR. :")

        #p_userid=input("USER ID: ")

        query5 = "insert into patients(p_n0,pname,sex,doa,disease,reports,prescription,appointedto,P_userid)values({},'{}','{}','{}','{}','{}','{}','{}','{}')".format(phone, name, sex, doa, disease, reports, prescription, app, user)

        mycursor.execute(query5)
        mycon.commit()

        print("=" * 184)
        print(" " * 70, "SUBMISSION DONE", " " * 50)
        print("=" * 184)

        signp()

    else:
        print("\nINVALID CODE")
        close()
#===========================side for doc================================#

def side():
    print('''1. View DOCTORS' Profile
2. visit Patients' Record
3. EXIT
ENTER YOUR CHOICE HERE : ''')

    side = int(input())

    if side == 1:
        name = input("ENTER THE NAME OF DOC PLEASE")

        query4 = "select * from doc where docname='{}'".format(name)
        mycursor.execute(query4)
        rec = mycursor.fetchall()

        if rec == []:
            print("\n NO SUCH DOCTOR FOUND")
            ttry()

        elif rec != []:
            for i in rec:
                print("\n DOC NAME: ", i[1])
                print("\n SPECILITY: ", i[2])
                print("\n USER ID : ", i[3])

            ttry()

    elif side == 2:
        print("*" * 50, "PATEINTS' side")

        print('''1. ADD RECORDs
2. VIEW RECORDs
3. DELETE RECORDs
4. EDIT/MODIFY any particular RECORDs''')

        while True:
            pch = int(input())

            if pch == 1:
                addp()

            elif pch == 2:
                viewp()

            elif pch == 3:
                deletep()

            elif pch == 4:
                updateurs()

            else:
                print("invalid output")

            ttry()

    else:
        close()


#===========================side for patient============================#

def sidep():
    print('''
\n 1.UPDATE YOUR RECORD
\n 2.VIEW YOUR REPORTS AND PRESCRIPTION
\nENTER YOUR CHOICE HERE :''')

    final2 = int(input())

    """print("please again enter your N A M E ")
nameany = input()"""

    if final2 == 1:
        updatep()

    elif final2 == 2:
        viewurs()

    else:
        print("INVALID INPUT")
        pass

    try2()
#===========================add new patient=============================#

def addp():

    print("\n ENTER THE FOLLOWING PATIENT'S DETAILS")

    while True:
        pno = input("PHONE NO :")

        if len(pno) == 10 and pno.isdigit():
            pno = int(pno)
            break

        else:
            print("INVALID PHONE NO")

            pno = int(input("""1.BACK TO MENU
2.ENTER PHONE NO. AGAIN"""))

            if pno == 1:
                ttry()

    email = input("enter email id :")
    pname = input("NAME :")
    sex = input("GENDER :")
    doa = input("DATE OF APPOINTMENT(yyyy/mm/dd) :")
    disease = input("enter patient's disease :")
    reports = input("REPORT'S URL :")
    prescription = input("PRESCRIPTION'S URL :")
    app = input("APPOINTED TO DR. (enter no):")

    a = str(pno)
    passw = name + a[-2:]

    query = "insert into user1(p_userid,p_password)values('{}','{}')".format(email, passw)

    query5 = "insert into patients(p_no,pname,sex,doa,disease,reports,prescription,appointedto,P_userid)values({},'{}','{}','{}','{}','{}','{}','{}','{}')".format(pno, pname, sex, doa, disease, reports, prescription, app, email)

    mycursor.execute(query)
    mycursor.execute(query5)
    mycon.commit()

    print("=" * 184)
    print(" " * 70, "RECORD ADDED", " " * 50)
    print("=" * 184)

    ttry()
  #===========================view patient===============================#

def viewp():

    query6 = "select * from patients"
    mycursor.execute(query6)
    rec = mycursor.fetchall()

    for i in rec:
        print(" Name :", i[1])
        print(" Mobile Number :", i[0])
        print(" Last date of Appointment:", i[3])
        print("-" * 180)

    print("\n ENTER THE NAME OF PATIENT WHOSE RECORD YOU WANT TO VIEW")
    pat_name = input("-")

    query7 = "select * from patients where pname='{}'".format(pat_name)
    mycursor.execute(query7)
    rec = mycursor.fetchall()

    for i in rec:
        print(i)

    print("=" * 184)

    print("""
WANT TO SEE DETAILED REPORTS/PRESCRIPTION ?
\n 1.YES \n 2.NO
""")

    rep = int(input())

    if rep == 2:
        ttry()

    elif rep == 1:
        print("""
\n 1. REPORT
\n 2. PRESCRIPTION
""")

        choose = int(input())

        if choose == 1:
            what = "reports"
            query8 = "select {} from patients where pname='{}'".format(what, pat_name)

            mycursor.execute(query8)
            rec = mycursor.fetchall()

            for i in range(len(rec)):
                a = list(rec[i])

                for j in a:
                    import webbrowser as wb
                    wb.open(j)

            print("=" * 184)
            print(" " * 77, "T H A N K    Y O U", " " * 50)
            print("=" * 184)
            ttry()

        elif choose == 2:
            what = "prescription"
            query8 = "select {} from patients where pname='{}'".format(what, pat_name)

            mycursor.execute(query8)
            rec = mycursor.fetchall()

            for i in range(len(rec)):
                a = list(rec[i])

                for j in a:
                    import webbrowser as wb
                    wb.open(j)

            print("=" * 184)
            print(" " * 77, "T H A N K    Y O U", " " * 50)
            print("=" * 184)
            ttry()

        else:
            print("""invalid input unable to process""")
            ttry()
#===========================view for patient============================#

def viewurs():

    print("please again enter your N A M E ")
    nameany = input()

    print('''WHAT YOU WANT TO VIEW

1.REPORT
2.prescription
''')

    rep = int(input())

    if rep == 1:
        what = "reports"

        query14 = "select {} from patients where pname='{}'".format(what, nameany)

        mycursor.execute(query14)
        rec = mycursor.fetchall()

        for i in range(len(rec)):
            a = list(rec[i])

            for j in a:
                import webbrowser as wb
                wb.open(j)

        print("=" * 184)
        print(" " * 77, "T H A N K    Y O U", " " * 50)
        print("=" * 184)

    elif rep == 2:
        what = "PRESCRIPTION"

        query14 = "select {} from patients where pname='{}'".format(what, nameany)

        mycursor.execute(query14)
        rec = mycursor.fetchall()

        for i in range(len(rec)):
            a = list(rec[i])

            for j in a:
                import webbrowser as wb
                wb.open(j)

        print("=" * 184)
        print(" " * 77, "T H A N K    Y O U", " " * 50)
        print("=" * 184)
#===========================delete patient===============================#

def deletep():

    query11 = "select * from patients"
    mycursor.execute(query11)
    rec = mycursor.fetchall()

    for i in rec:
        print(" Name :", i[1])
        print(" Mobile Number :", i[0])
        print(" Last date of Appointment:", i[3])
        print("-" * 180)

    print("ENTER THE NAME OF PATIENT WHOSE RECORD YOU WANT TO DELETE ")
    pat_name = input("-")

    query12 = "delete from patients where pname='{}'".format(pat_name)

    mycursor.execute(query12)
    mycon.commit()

    print("=" * 180)
    print("RECORD DELETED")
    print("=" * 180)

    ttry()
#=========================== UPDATE patient ============================#

def updateurs():

    query6 = "select * from patients"
    mycursor.execute(query6)
    rec = mycursor.fetchall()

    for i in rec:
        print(" Name :", i[1])
        print(" Mobile Number :", i[0])
        print(" Last date of Appointment:", i[3])
        print("-" * 180)

    print("\n ENTER THE NAME OF PATIENT WHOSE RECORD YOU WANT TO UPDATE")
    pat_name = input("-")

    print('''\n WHAT YOU WANT TO CHANGE
1.REPORT
2.PRESCRIPTION''')

    ch = int(input())

    print('''\n ENTER THE NEW LINK ''')
    up = input("-")

    if ch == 1:
        query7 = "update patients set reports='{}' where pname='{}'".format(up, pat_name)

        mycursor.execute(query7)
        mycon.commit()

        print("=" * 184)
        print(" " * 77, "UPDATE DONE", " " * 50)
        print("=" * 180)

        ttry()

    elif ch == 2:
        query7 = "update patients set prescription='{}' where pname='{}'".format(up, pat_name)

        mycursor.execute(query7)
        mycon.commit()

        print("=" * 184)
        print(" " * 77, "UPDATE DONE", " " * 50)
        print("=" * 180)

        ttry()
#===========================update for user=============================#

def updatep():

    print("please again enter your N A M E ")
    nameany = input()

    print('''WHAT YOU WANT TO UPDATE
1.reports
2.prescription''')

    ch = int(input(""))

    print('''\n ENTER THE NEW LINK ''')
    up = input(">>>")

    if ch == 1:
        query7 = "update patients set reports='{}' where pname='{}'".format(up, nameany)

        mycursor.execute(query7)
        mycon.commit()

        print("=" * 184)
        print(" " * 77, "UPDATE DONE", " " * 50)
        print("=" * 180)

    elif ch == 2:
        query7 = "update patients set prescription='{}' where pname='{}'".format(up, nameany)

        mycursor.execute(query7)
        mycon.commit()

        print("=" * 184)
        print(" " * 77, "UPDATE DONE", " " * 50)
        print("=" * 180)
#===============================EXIT====================================#

import sys

def close():

    mycon.commit()
    mycon.close()

    if mycon.is_connected():
        print("still connected")

    else:
        print('\nconnection closed successfully.')

    sys.exit()
#===========================LOOP1 (DOC)===============================#

def ttry():

    while True:
        print('''\n WANNA CONTINUE WITH MAIN MENU?
\n 1.YES
\n 2.NO (EXIT THE PROGRAM)''')

        yn = int(input())

        if yn == 1:
            side()
            continue

        elif yn == 2:
            close()

            print("=" * 184)
            print(" " * 77, "T H A N K    Y O U", " " * 50)
            print("=" * 184)
#===========================LOOP2 (P)==================================#

def try2():

    while True:
        print('''\n WANNA CONTINUE WITH MAIN MENU?
\n 1.YES
\n 2.NO (EXIT THE PROGRAM)''')

        yn = int(input())

        if yn == 2:
            close()

        elif yn == 1:
            print('''
\n 1.UPDATE YOUR RECORD
\n 2.VIEW YOUR REPORTS AND PRESCRIPTION
\n ENTER YOUR CHOICE HERE :''')

            final2 = int(input())

            #print("please again enter your N A M E ")
            #nameany=input()

            if final2 == 1:
                updatep()

            elif final2 == 2:
                viewurs()

            continue

            print("=" * 184)
            print(" " * 77, "T H A N K    Y O U", " " * 50)
            print("=" * 184)          
#===========================MAIN BODY===================================#

print("*" * 180)
print(" " * 77, "W E L C O M E", " " * 50)
print("*" * 180)

print(" " * 70, "press *E N T E R* key to Continue")

hospi()
any = input()

print('''1.NEW REGISTRATION
\n2. LOGIN WITH AN EXISTING ID
\n ENTER YOUR CHOICE HERE : ''')

var1 = int(input())

if var1 == 1:

    print('''1. DOCTOR REGISTRATION
2. PATIENT REGISTRATION
\n ENTER YOUR CHOICE HERE : ''')

    final = int(input())

    if final == 1:
        registerdoc()

    elif final == 2:
        registerp()

    else:
        print("\nINVALID INPUT")
        close()

elif var1 == 2:

    print('''\n 1. DOCTOR LOGIN
\n 2. PATIENT LOGIN
\n ENTER YOUR CHOICE :''')

    var2 = int(input())

    if var2 == 1:
        signdoc()

    elif var2 == 2:
        signp()

    else:
        print("\nINVALID INPUT")
        close()

else:
    print("\nINVALID INPUT")
    close()          
