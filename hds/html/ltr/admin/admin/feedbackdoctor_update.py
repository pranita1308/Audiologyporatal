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

#Basic Details
patientname = form.getvalue('patientname')
datevisit = form.getvalue('datevisit')
doctorname = form.getvalue('doctorname')
scheduling = form.getvalue('scheduling')
waitingtime = form.getvalue('waitingtime')
explanation = form.getvalue('explanation')
attentiveness = form.getvalue('attentiveness')
treatment = form.getvalue('treatment')
treatmentplan = form.getvalue('treatmentplan')
qualityofcare = form.getvalue('qualityofcare')
cleanliness = form.getvalue('cleanliness')
staffbehaviour = form.getvalue('staffbehaviour')
recommendation = form.getvalue('recommendation')
additionalnotes = form.getvalue('additionalnotes')

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)
mycursor=mydb.cursor(dictionary=True)
query = f"""UPDATE doctorfeedback SET patientname = '{patientname}', datevisit = '{datevisit}' additionalnotes = '{additionalnotes}' WHERE id = {id}"""
#print(query)

mycursor.execute(query)
mydb.commit()

print('''
    <script>alert("!!! Feedback Updated Successfully !!!");
        location.href="feedbackdoctorlist.py";
    </script>''')
except mysql.connector.Error as err:
    print("<html><body>")
    print(f"<h2>Error: {err}</h2>")
    print("</body></html>")
finally:
    cursor.close()
    conn.close()
