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

query = f"SELECT * FROM leaveform WHERE id = {d_id}"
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
            <form id="stepForm" action="leave_update.py" method="post" enctype="multipart/form-data">
                <div class="step" id="step1">
                    <center><h2>Doctor Leave Application</h2></center><br>
                    <div class="form-group"> 
                        <label>Sr No.</label><br>
                        <input type="text" class="form-control" name="id" id="id" value="{myresult['id']}" readonly >
                    </div>
                    
                    <div class="col-md-12">
                    <div class="row">
                    <div class="col-md-4">
                        <label for="firstName">First Name</label>
                        <input type="text" class="form-control" id="fname" value="{myresult['fname']}" name="fname" required>
                    </div>
                    <div class="col-md-4">
                        <label for="middleName">Middle Name</label>
                        <input type="text" class="form-control" id="mname" value="{myresult['mname']}" name="mname" required>
                    </div>
                    <div class="col-md-4">
                        <label for="lastName">Last Name</label>
                        <input type="text" class="form-control" id="lname" value="{myresult['lname']}" name="lname" required>
                    </div>
                    </div>
                    </div><br>
                    
                    
                    <div class="col-md-12">
                <div class="row">
                <div class="col-md-4">
                <label for="specialisation">Specialisation</label><br>
                <select class="form-control" name="specialisation" id="specialisation" value="{myresult['specialisation']}" aria-describedby="emailHelp" required>
                        <option value="">Please select specialisation … </option>
                        <option value="Neurologist">Neurologist</option>
                        <option value="Oncologist">Oncologist</option>
                        <option value="Oncologist">Audiologist</option>
                        <option value="Orthopedic">Orthopedic</option>
                        <option value="Opthalmologists">Opthalmologists</option>
                        <option value="Dentist">Dentist</option>
                        <option value="Cardiologist">Cardiologist</option>
                        <option value="Gynecologist">Gynecologist</option>
                        <option value="EyeSpecialist">Eye specialist</option>
                        <option value="Dermatologist">Dermatologist</option>
                        <option value="Other">Other</option>
                    </select>
                </div>
                
                <div class="col-md-4">
                    <label for="department">Department</label>
                    <input type="text" class="form-control" id="department" name="department" value="{myresult['department']}" required>
                </div>
                
                <div class="col-md-4">
                    <label for="doctorid">Doctor ID</label>
                    <input type="text" class="form-control" id="doctorid" name="doctorid" value="{myresult['doctorid']}" required>
                </div>
                </div>
        </div><br><br>
        
               <div class="col-md-12">
                <h5>Emergency contact on leave</h5><br>
                <div class="row">
                 <div class="col-md-6">
                    <label for="mobno">Mobile Number</label>
                    <input type="tel" class="form-control" id="mobno" name="mobno" value="{myresult['mobno']}" required>
                </div>
                <div class="col-md-6">
                    <label for="email">Email</label>
                    <input type="email" class="form-control" id="email" name="email" value="{myresult['email']}" required>
                 </div>
                </div>
        </div><br>
            
                
                <div class="col-md-12"><br>
                <h5>Leave Details :</h5><br>
                <div class="row">
                <div class="col-md-12">
                    <label for="typeofleave">Type of Leave: [Sick Leave / Annual Leave / Personal Leave / Other]</label>
                    <input type="text" class="form-control" id="typeofleave" name="typeofleave" value="{myresult['typeofleave']}" required>
                </div>
                </div>
        </div>
        
            <div class="col-md-12"><br>
                <div class="col-md-12">
                <label for="leavereason">Reason for Leave</label><br>
                <textarea class="form-control" id="leavereason" name="leavereason" value="{myresult['leavereason']}"  placeholder="Detailed reason provide a brief explanation or note Confidential" rows="4" >
                </textarea>
                </div>
        </div><br>
                
            <div class="col-md-12">
                <div class="row">
                <div class="col-4">
                <label>Total Number of Days</label>
                    <input type="number" class="form-control" placeholder="Enter Number of Days" id="numberdays" name="numberdays" value="{myresult['numberdays']}">
                </div>
                <div class="col-4">
                <label>Leave Start Date</label>
                    <input type="date" class="form-control" placeholder="Start Date" id="startdate" name="startdate" value="{myresult['startdate']}">
                </div>
                <div class="col-4">
                <label>Leave End Date</label>
                    <input type="date" class="form-control" placeholder="End Date" id="endate" name="endate" value="{myresult['endate']}">
                </div>
                </div>
        </div><br><br>
               
               
            <div class="col-md-12">
            <h5>Coverage During Absence</h5><br>
            <div class="col-12">
                <label>Assigned Covering Doctor</label>
                <input type="text" class="form-control" placeholder="Name of the colleague covering" id="coveringdoctor" name="coveringdoctor" value="{myresult['coveringdoctor']}">
            </div>
            </div><br><br>
                
                
                <div class="col-md-12">
               <h5>Contact Information of Covering Doctor</h5><br>
               <div class="row">
                <div class="col-md-6">
                    <label for="mobile">Mobile Number</label>
                    <input type="tel" class="form-control" id="mobile" name="mobile" value="{myresult['mobile']}" required>
                </div>
                <div class="col-md-6">
                    <label for="emailid">Email</label>
                    <input type="email" class="form-control" id="emailid" name="emailid" value="{myresult['emailid']}" required>
                 </div>
                </div>
        </div><br>
        
        <div class="col-md-12"><br>
            <h5>Brief Details</h5>
          <label for="specificnote">Any specific instructions or notes for the covering doctor: </label>                
          <textarea class="form-control" id="specificnote" name="specificnote" value="{myresult['specificnote']}" placeholder="Additional suggetion for Patient type here....." rows="4" >
                </textarea>
                </div>
        </div><br>
        
                
                    <center><button type="submit" class="btn">Update</button></center>
                </div>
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
