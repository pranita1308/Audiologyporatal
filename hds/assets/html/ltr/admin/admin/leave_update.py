#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-type: text/html\n")
form=cgi.FieldStorage()
#print(form)
id=form.getvalue('id')
#print(id)
fname = form.getvalue('fname')
mname = form.getvalue('mname')
lname = form.getvalue('lname')
specialisation = form.getvalue('specialisation')
department = form.getvalue('department')
doctorid = form.getvalue('doctorid')
mobno = form.getvalue('mobno')
email = form.getvalue('email')
typeofleave = form.getvalue('typeofleave')
leavereason = form.getvalue('leavereason')
numberdays = form.getvalue('numberdays')
startdate = form.getvalue('startdate')
endate = form.getvalue('endate')
coveringdoctor = form.getvalue('coveringdoctor')
mobile = form.getvalue('mobile')
emailid = form.getvalue('emailid')
specificnote = form.getvalue('specificnote')

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)
mycursor=mydb.cursor(dictionary=True)
query = f"""UPDATE leaveform SET fname = '{fname}', mname = '{mname}', lname = '{lname}', specialisation = '{specialisation}', department = '{department}', doctorid = '{doctorid}', mobno = '{mobno}', email = '{email}', typeofleave = '{typeofleave}', leavereason = '{leavereason}', numberdays = '{numberdays}', startdate = '{startdate}', endate = '{endate}', coveringdoctor = '{coveringdoctor}', mobile = '{mobile}', emailid = '{emailid}', specificnote = '{specificnote}' WHERE id = {id}"""
#print(query)

mycursor.execute(query)
mydb.commit()

print('''
    <script>alert("!!! Leave List Updated Successfully !!!");
        location.href="leavelist.py";
    </script>''')