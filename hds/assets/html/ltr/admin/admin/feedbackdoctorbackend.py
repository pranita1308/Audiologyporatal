#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()
print("Content-Type: text/html\n")
form = cgi.FieldStorage()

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


fields = [patientname, datevisit, doctorname, scheduling, waitingtime, explanation, attentiveness, treatment, treatmentplan,  qualityofcare, cleanliness, staffbehaviour, recommendation, additionalnotes]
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
    cursor.execute("""INSERT INTO doctorfeedback (patientname, datevisit, doctorname, scheduling, waitingtime, explanation, attentiveness, treatment, treatmentplan,  qualityofcare, cleanliness, staffbehaviour, recommendation, additionalnotes) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                   (patientname, datevisit, doctorname, scheduling, waitingtime, explanation, attentiveness, treatment, treatmentplan,  qualityofcare, cleanliness, staffbehaviour, recommendation, additionalnotes))
    conn.commit()
    print(f'''
<script>alert("!!!Thank You For Feedback!!!");
    location.href="feedbackdoctorlist.py";
</script>''')
except mysql.connector.Error as err:
    print("<html><body>")
    print(f"<h2>Error: {err}</h2>")
    print("</body></html>")
finally:
    cursor.close()
    conn.close()
