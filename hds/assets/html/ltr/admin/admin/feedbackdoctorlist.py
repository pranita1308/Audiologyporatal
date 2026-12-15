#!C:/Python312/python.exe
import cgi
import cgitb
import header
import mysql.connector
cgitb.enable()
print(header.homehtml)
print("Content-type: text/html\n")

form=cgi.FieldStorage()

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)


mycursor=mydb.cursor(dictionary=True)

query=f'''SELECT * FROM doctorfeedback'''
#print(query)

mycursor.execute(query)
myresult=mycursor.fetchall()
#print(myresult)

tr_html=''
for x in myresult:
    tr_html+=f'''
        <tr>
            <td>
                <a href="feedbackdoctor_edit.py?d_id={x['id']}"><button class="btn btn-success" ><i class="fas fa-edit"></i> </button></a><br><br>
                <a href="feedbackdoctor_delete.py?d_id={x['id']}"><button class="btn btn-danger" ><i class="fas fa-trash-alt"></i> </button></a>
            </td>
            <td>{x['id']}</td>
            <td>{x['patientname']}</td>
            <td>{x['datevisit']}</td>
            <td>{x['doctorname']}</td>
            <td>{x['scheduling']}</td>
            <td>{x['waitingtime']}</td>
            <td>{x['explanation']}</td>
            <td>{x['attentiveness']}</td>
            <td>{x['treatment']}</td>
            <td>{x['treatmentplan']}</td>
            <td>{x['qualityofcare']}</td>
            <td>{x['cleanliness']}</td>
            <td>{x['staffbehaviour']}</td>
            <td>{x['recommendation']}</td>
            <td>{x['additionalnotes']}</td>
        </tr>
    '''

# Pagination controls

# Search form and table display
print(f'''
<div class="page-wrapper">
<div class="page-breadcrumb">
                <div class="row">
                    <div class="col-5 align-self-center">
                        <h4 class="page-title">Admin's Panel</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                <ol class="breadcrumb">
                                    <li class="breadcrumb-item"><a href="dashboard.py">Home</a></li>
                                    <li class="breadcrumb-item active" aria-current="page">Feedback List</li>
                                </ol>
                            </nav>
                        </div>
                    </div>
                    <div class="col-7 align-self-center">   
                    </div>
                </div>
            </div>
<div class="container-fluid">     
 <div class="row">
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body">
                                <center><h2 class="card-title">Feedback List</h2></center>  
                                <div class="table-responsive">
                                    <table id="multi_control" class="table table-striped table-bordered display" style="width:100%">                                 
                                <thead>
                                      <tr style="background-color:powderblue;">
                                           <th>Action</th>
                                                <th scope="col">Sr. No.</th>
                                                <th scope="col">Patient Name</th>
                                                <th scope="col">Date Of Visit</th>
                                                <th scope="col">Doctor Name</th>
                                                <th scope="col">Schedule</th>
                                                <th scope="col">Waiting Time</th>
                                                <th scope="col">Explanation ID</th>
                                                <th scope="col">Attentiveness</th>
                                                <th scope="col">Treatment</th>
                                                <th scope="col">Treatment Plan</th>
                                                <th scope="col">Quality Of Care</th>
                                                <th scope="col">Cleanliness</th>
                                                <th scope="col">Staff Behaviour</th>
                                                <th scope="col">Recommendation</th>
                                                <th scope="col">Additional Notes</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            {tr_html}
                                        </tbody>
                                    </table>
                                </div>
                            </div>
                        </div>
                    </div>
          
        <footer class="footer text-center">All Rights Reserved by <a href="https://wolfox.in">Wolfox Services Pvt.Ltd.</a></footer>
</div>

<script src="../../assets/libs/jquery/dist/jquery.min.js"></script>
    <!-- Bootstrap tether Core JavaScript -->
    <script src="../../assets/libs/popper.js/dist/umd/popper.min.js"></script>
    <script src="../../assets/libs/bootstrap/dist/js/bootstrap.min.js"></script>
    <!-- apps -->
    <script src="../../dist/js/app.min.js"></script>
    <script src="../../dist/js/app.init.js"></script>
    <script src="../../dist/js/app-style-switcher.js"></script>
    <!-- slimscrollbar scrollbar JavaScript -->
    <script src="../../assets/libs/perfect-scrollbar/dist/perfect-scrollbar.jquery.min.js"></script>
    <script src="../../assets/extra-libs/sparkline/sparkline.js"></script>
    <!--Wave Effects -->
    <script src="../../dist/js/waves.js"></script>
    <!--Menu sidebar -->
    <script src="../../dist/js/sidebarmenu.js"></script>
    <!--Custom JavaScript -->
    <script src="../../dist/js/custom.min.js"></script>
    <!--This page plugins -->
    <script src="../../assets/extra-libs/DataTables/datatables.min.js"></script>
    <!-- start - This is for export functionality only -->
    <script src="../../../../../../../cdn.datatables.net/buttons/1.5.1/js/dataTables.buttons.min.js"></script>
    <script src="../../../../../../../cdn.datatables.net/buttons/1.5.1/js/buttons.flash.min.js"></script>
    <script src="../../../../../../../cdnjs.cloudflare.com/ajax/libs/jszip/3.1.3/jszip.min.js"></script>
    <script src="../../../../../../../cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/pdfmake.min.js"></script>
    <script src="../../../../../../../cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/vfs_fonts.js"></script>
    <script src="../../../../../../../cdn.datatables.net/buttons/1.5.1/js/buttons.html5.min.js"></script>
    <script src="../../../../../../../cdn.datatables.net/buttons/1.5.1/js/buttons.print.min.js"></script>
    <script src="../../dist/js/pages/datatable/datatable-advanced.init.js"></script>
</body>
</html>
''')
