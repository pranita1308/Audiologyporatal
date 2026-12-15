#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")
form = cgi.FieldStorage()
#Personal Details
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


fields = [fname, mname, lname, specialisation, department, doctorid, mobno, email, typeofleave,  leavereason, numberdays, startdate, endate, coveringdoctor, mobile, emailid, specificnote]
for i in range(len(fields)):
    if fields[i] is None:
        fields[i] = ""

conn = mysql.connector.connect(
    user='root',
    password='',
    host='localhost',
    database='hds'
)

cursor = conn.cursor()

try:
    cursor.execute("""INSERT INTO leaveform (fname, mname, lname, specialisation, department, doctorid, mobno, email, typeofleave,  leavereason, numberdays, startdate, endate, coveringdoctor, mobile, emailid, specificnote) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                   (fname, mname, lname, specialisation, department, doctorid, mobno, email, typeofleave,  leavereason, numberdays, startdate, endate, coveringdoctor, mobile, emailid, specificnote))
    conn.commit()
    print(f'''
<script>alert("!!!Successfully Applied For Leave !!!");
    location.href="leavelist.py";
</script>''')
except mysql.connector.Error as err:
    print("<html><body>")
    print(f"<h2>Error: {err}</h2>")
    print("</body></html>")
finally:
    cursor.close()
    conn.close()
