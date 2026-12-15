#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-type: text/html\n")
form=cgi.FieldStorage()

fname = form.getvalue('fname')
mname = form.getvalue('mname')
lname = form.getvalue('lname')
momname = form.getvalue('momname')
gender = form.getvalue('gender')
dob = form.getvalue('dob')
age = form.getvalue('age')
blood_grp = form.getvalue('bloodgroup')
doct_refference = form.getvalue('refference')
mobno = form.getvalue('mobno')
email = form.getvalue('email')
occuption = form.getvalue('occuption')
relation = form.getvalue('relation')
password = form.getvalue('password')
country = form.getvalue('country')
state = form.getvalue('states')
city = form.getvalue('city')
area = form.getvalue('area')
bld_name = form.getvalue('bld_name')
pincode = form.getvalue('pincode')

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)

mycursor=mydb.cursor(dictionary=True)

query = """
INSERT INTO patient (
    firstname, middlename, lastname, mothername, gender,
    dob, age, bld_grp, doct_refference, mobno,
    email, occuption, relation, password, country,
    state, city, area, bld_name, pincode
)
VALUES (
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s
)
"""

values = (
    fname, mname, lname, momname, gender,
    dob, age, blood_grp, doct_refference, mobno,
    email, occuption, relation, password, country,
    state, city, area, bld_name, pincode
)



mycursor.execute(query, values)
mydb.commit()

print(f'''
<script>alert("!!! Patient Register Successfully !!!");
    location.href="dashboard.py";
</script>''')