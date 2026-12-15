#!C:/Python312/python.exe
import cgi
import cgitb
import mysql.connector
import header
cgitb.enable()
print(header.homehtml)
print("Content-type: text/html\n")

form = cgi.FieldStorage()
d_id = form.getvalue('d_id')

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="hds"
)

mycursor = mydb.cursor(dictionary=True)

query = f"SELECT * FROM receipt WHERE id = {d_id}"
mycursor.execute(query)
myresult = mycursor.fetchone()

print(f'''
        <!-- ============================================================== -->
        <!-- End Topbar header -->
        <!-- ============================================================== -->
        <!-- ============================================================== -->
        <!-- Left Sidebar - style you can find in sidebar.scss  -->
        <!-- ============================================================== -->
        <!-- ============================================================== -->
        <!-- End Left Sidebar - style you can find in sidebar.scss  -->
        <!-- ============================================================== -->
        <!-- ============================================================== -->
        <!-- Page wrapper  -->
        <!-- ============================================================== -->
        <div class="page-wrapper">
            <!-- ============================================================== -->
            <!-- Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
            <!-- End Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
            <!-- Container fluid  -->
            <!-- ============================================================== -->
            <div class="container-fluid">
                <!-- ============================================================== -->
                <!-- Start Page Content -->
                <!-- ============================================================== -->
                <div class="row">
                    <!-- ============================================================== -->
                    <!-- Example -->
                    <!-- ============================================================== -->
                    <!-- ============================================================== -->
                    <!-- Example -->
                    <!-- ============================================================== -->
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body wizard-content">
            <form id="stepForm" action="receiptdoctor_update.py" method="post" enctype="multipart/form-data">
                <div class="step" id="step1">
                    <center><h2>Receipt Form</h2></center><br>
            <div class="form-group"> 
                <label>Sr No.</label><br>
                <input type="text" class="form-control" name="id" id="id" value="{myresult['id']}" readonly >
            </div>
                    
            <div class="col-md-12">
            <h5>Patient Information</h5><br>
            <div class="row">
                <div class="col-md-6">
                <label for="patientName">Patient Full Name</label>
                <input type="text" class="form-control" id="patientname" name="patientname" placeholder="Enter Patient Full Name" value="{myresult['patientname']}" required>
                </div>
                
                <div class="col-md-6">
                <label for="address">Address</label>
                <input type="text" class="form-control" id="address" name="address" placeholder="Enter Address" value="{myresult['address']}" required>
                </div>
                </div>
            </div><br>
                
            <div class="col-md-12">
            <div class="row">
                <div class="col-md-4">
                <label for="dateofbirth">Date of Birth</label>
                <input type="date" class="form-control" id="dateofbirth" name="dateofbirth" value="{myresult['dateofbirth']}" required>
                </div>
                
                <div class="col-md-4">
                <label for="age">Patient Age</label>
                <input type="number" class="form-control" id="age" name="age" placeholder="Enter Patient Age" value="{myresult['age']}" required>
                </div>
                
                <div class="col-md-4">
                <label for="phonenumber">Phone Number</label>
                <input type="tel" class="form-control" id="phonenumber" name="phonenumber" placeholder="Enter Phone No" value="{myresult['phonenumber']}" required>
                </div>
            </div>
            </div><br><br>
            
            <div class="col-md-12">
            <h5>Visit Information</h5><br>
            <div class="row">
                <div class="col-md-4">
                <label for="visitdate">Date of Visit</label>
                <input type="date" class="form-control" id="visitdate" name="visitdate" value="{myresult['visitdate']}" required>
                </div>
                
                <div class="col-md-4">
                <label for="doctorname">Doctor Name</label>
                <input type="text" class="form-control" id="doctorname" name="doctorname" placeholder="Enter Doctor Name" value="{myresult['doctorname']}" required>
                </div>
                
                <div class="col-md-4">
                <label for="appointmenttime">Appointment Time</label>
                <input type="time" class="form-control" id="appointmenttime" name="appointmenttime" value="{myresult['appointmenttime']}" required>
                </div>
            </div>
            </div><br><br>
            
            <div class="col-md-12">
                <h5>Medicine For Patient</h5>
                <label for="medicine">Description:</label>
                <textarea class="form-control" id="medicine" name="medicine" value="{myresult['medicine']}" placeholder="Medicine priscription for Patient Type here....." rows="4" required></textarea>
            </div><br><br>
            
            <div class="col-md-12">
            <h5>Payment Details</h5><br>
            <div class="row">
            <div class="col-md-4">
                <label for="paymentmethod">Payment Method:</label>
                <select class="form-control" id="paymentmethod" name="paymentmethod" value="{myresult['paymentmethod']}" required>
                    <option value="Cash">Please Mention</option>
                    <option value="Cash">Cash</option>
                    <option value="Credit Card">Credit Card</option>
                    <option value="Debit Card">Debit Card</option>
                    <option value="Check">Check</option>
                </select>
                </div>

                <div class="col-md-4">
                <label for="amountpaid">Amount Paid:</label>
                <input type="text" class="form-control" id="amountpaid" placeholder="Enter Amount" name="amountpaid" value="{myresult['amountpaid']}" required>
                </div>

                <div class="col-md-4">
                <label for="transactionId">Transaction ID:</label>
                <input type="text" class="form-control" id="transactionId" placeholder="Mention Transaction ID" name="transactionId" value="{myresult['transactionId']}">
                </div>
            </div>
            </div><br><br>

            <div class="col-md-12">
                <h5>Additional Notes For Patient</h5>
                <textarea class="form-control" id="additionalnotes" name="additionalnotes" value="{myresult['additionalnotes']}" placeholder="Additional suggetion for Patient type here....." rows="4"></textarea>
            </div><br>

            <center><button type="submit" class="btn">Update</button></center>
        </form>
    </div>
</div>

    <script>
        document.addEventListener("DOMContentLoaded", function () {{
            var currentStep = 0;
            var steps = document.querySelectorAll(".step");

            function showStep(step) {{
                steps.forEach(function (stepElement, index) {{
                    stepElement.classList.toggle("active", index === step);
                }});
            }}

            document.querySelectorAll(".next-btn").forEach(function (button) {{
                button.addEventListener("click", function () {{
                    if (currentStep < steps.length - 1) {{
                        currentStep++;
                        showStep(currentStep);
                    }}
                }});
            }});

            document.querySelectorAll(".prev-btn").forEach(function (button) {{
                button.addEventListener("click", function () {{
                    if (currentStep > 0) {{
                        currentStep--;
                        showStep(currentStep);
                    }}
                }});
            }});

            showStep(currentStep);
        }});
    </script>

    
                <!-- row -->
                <!-- .row -->
                <!-- /.row -->
                <!-- Row -->
                <!-- .row -->
                <!-- /.row -->
                <!-- .row -->
                <!-- /.row -->
                <!-- .row -->
                <!-- .row -->
                <!-- /.row -->
                <!-- row -->
                <!-- Row -->
                <!-- Row -->
                <!-- ============================================================== -->
                <!-- End PAge Content -->
                <!-- ============================================================== -->
                <!-- ============================================================== -->
                <!-- Right sidebar -->
                <!-- ============================================================== -->
                <!-- .right-sidebar -->
                <!-- ============================================================== -->
                <!-- End Right sidebar -->
                <!-- ============================================================== -->
            </div>
            <!-- ============================================================== -->
            <!-- End Container fluid  -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
            <!-- footer -->
            <!-- ============================================================== -->
            <footer class="footer text-center">
       All Rights Reserved by Xtreme admin. Designed and Developed by <a href="https://wolfox.in">Wolfox</a>.
</footer>
            <!-- ============================================================== -->
            <!-- End footer -->
            <!-- ============================================================== -->
        </div>
        <!-- ============================================================== -->
        <!-- End Page wrapper  -->
        <!-- ============================================================== -->
    </div>
    <!-- ============================================================== -->
    <!-- End Wrapper -->
    <!-- ============================================================== -->
    <!-- ============================================================== -->
    <!-- customizer Panel -->
    <!-- ============================================================== -->
    <div class="chat-windows"></div>
    <!-- ============================================================== -->
    <!-- All Jquery -->
    <!-- ============================================================== -->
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
  
</body>
</html>
''')
