#!C:/Python312/python.exe
import cgi
import os
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")
form = cgi.FieldStorage()
#Patient Information
patientname = form.getvalue('patientname')
address = form.getvalue('address')
dateofbirth = form.getvalue('dateofbirth')
age = form.getvalue('age')
phonenumber = form.getvalue('phonenumber')

#Visit Information
visitdate = form.getvalue('visitdate')
doctorname = form.getvalue('doctorname')
appointmenttime = form.getvalue('appointmenttime')

#Medicine For Patient
medicine = form.getvalue('medicine')

#Payment Details
paymentmethod = form.getvalue('paymentmethod')
amountpaid = form.getvalue('amountpaid')
transactionId = form.getvalue('transactionId')

#Additional Notes For Patient
additionalnotes = form.getvalue('additionalnotes')

fields = [patientname, address, dateofbirth, age, phonenumber, visitdate, doctorname, appointmenttime, medicine, paymentmethod, amountpaid, transactionId, additionalnotes]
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
    cursor.execute("""INSERT INTO receipt (patientname, address, dateofbirth, age, phonenumber, visitdate, doctorname, appointmenttime, medicine, paymentmethod, amountpaid, transactionId, additionalnotes) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                   (patientname, address, dateofbirth, age, phonenumber, visitdate, doctorname, appointmenttime, medicine, paymentmethod, amountpaid, transactionId, additionalnotes))
    conn.commit()
    print(f'''
<script>alert("!!! Record Entered in Receiptlist Successfully !!!");
    location.href="receiptdoctorlist.py";
</script>''')
except mysql.connector.Error as err:
    print("<html><body>")
    print(f"<h2>Error: {err}</h2>")
    print("</body></html>")
finally:
    cursor.close()
    conn.close()
