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

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)

mycursor=mydb.cursor(dictionary=True)
query = f"""UPDATE receipt SET patientname = '{patientname}', address = '{address}', dateofbirth = '{dateofbirth}', age = '{age}', phonenumber = '{phonenumber}', visitdate = '{visitdate}', doctorname = '{doctorname}', appointmenttime = '{appointmenttime}', medicine = '{medicine}', paymentmethod = '{paymentmethod}', amountpaid = '{amountpaid}', transactionId = '{transactionId}', additionalnotes = '{additionalnotes}' WHERE id = {id}"""
#print(query)

mycursor.execute(query)
mydb.commit()

print('''
    <script>alert("!!! Receipt Record Updated Successfully !!!");
        location.href="receiptdoctorlist.py";
    </script>''')