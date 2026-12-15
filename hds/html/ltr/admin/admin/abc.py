#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

# HTML Header and CSS/JS includes
print("Content-type: text/html\n")
print('''<!DOCTYPE html>
<html>
<head>
    <title>Patient Agewise Report</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        /* Reset body margin and padding to reduce gaps */
        body {
            margin: 0;
            padding: 0;
            display: flex;
            flex-direction: column;
            align-items: center;  /* Center the content */
            justify-content: center;  /* Center vertically */
            height: 100vh;  /* Full viewport height */
            background-color: #f8f8f8;  /* Optional background color */
        }
        /* Ensure canvas has a smaller height and width */
        #ageDoughnutChart {
            height: 150px;  /* Decrease the height of the chart */
            width: 150px;    /* Decrease the width of the chart */
        }
        h2 {
            margin-bottom: 20px;  /* Space between title and chart */
        }
    </style>
</head>
<body>
<h2>Age-wise Distribution of Patients :</h2>
<canvas id="ageDoughnutChart"></canvas>

''')

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)

# Query to fetch patient data
query = "SELECT * FROM patient"
mycursor = mydb.cursor(dictionary=True)
mycursor.execute(query)
myresult = mycursor.fetchall()

# Age-wise patient distribution
age_range = range(0, 7)  # Ages 0 to 6
age_counts = {age: sum(1 for x in myresult if x['age'] == age) for age in age_range}

# Define different colors for each age group
age_colors = ['#FF5733', '#33FF57', '#3357FF', '#FF33A1', '#33FFF2', '#FFC733', '#A133FF']

# Create the age-wise doughnut chart
print(f'''
    <script src="https://code.jquery.com/jquery-3.5.1.js"></script>

    <script>
    // Age-wise Patient Doughnut Chart
    var ctxDoughnut = document.getElementById('ageDoughnutChart').getContext('2d');
    var ageDoughnutChart = new Chart(ctxDoughnut, {{
        type: 'doughnut',
        data: {{
            labels: ['0', '1', '2', '3', '4', '5', '6'],  // Age groups
            datasets: [{{
                label: 'Number of Patients',
                data: [{age_counts[0]}, {age_counts[1]}, {age_counts[2]}, {age_counts[3]}, {age_counts[4]}, {age_counts[5]}, {age_counts[6]}],
                backgroundColor: {age_colors},  // Use different colors for each segment
            }}]
        }},
        options: {{
            responsive: true,
            maintainAspectRatio: false,
            plugins: {{
                title: {{
                    display: true,
                    text: 'Age-wise Distribution of Patients'
                }},
                legend: {{
                    display: true,
                    position: 'top',
                }},
            }}
        }}
    }});
    </script>
</body>
</html>
''')
