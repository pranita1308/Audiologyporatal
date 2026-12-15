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

query = f"SELECT * FROM doctorfeedback WHERE id = {d_id}"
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
            <form id="stepForm" action="feedbackdoctor_update.py" method="post" enctype="multipart/form-data">
                <div class="step" id="step1">
                    <center><h2>Doctor Leave Application</h2></center><br>
                    <div class="form-group"> 
                        <label>Sr No.</label><br>
                        <input type="text" class="form-control" name="id" id="id" value="{myresult['id']}" readonly >
                    </div>
                    
                    
        <div class="col-md-12">
          <h5>Basic Details :</h5><br>
            <div class="row">
                <div class="col-md-4">
                    <label for="patientname">Name</label>
                    <input type="text" class="form-control" id="patientname" name="patientname" value="{myresult['patientname']}" placeholder="Enter Patient Full Name" required>
                </div>
                <div class="col-md-4">
                    <label for="datevisit">Date of Visit</label>
                    <input type="date" class="form-control" id="datevisit" name="datevisit" value="{myresult['datevisit']}" required>
                </div>
                <div class="col-md-4">
                    <label for="doctorname">Name of Doctor</label>
                    <input type="text" class="form-control" id="doctorname" name="doctorname" value="{myresult['doctorname']}" placeholder="Enter Patient Full Name" required>
                </div>
            </div>
        </div><br><br>

        <!-- Appointment Scheduling -->
        <div class="col-md-12">
            <h5>Appointment Scheduling :</h5><br>
            <label>How would you rate the ease of scheduling your appointment?</label><br>
            
            <input type="radio" id="scheduling" name="scheduling" value="excellent">
            <label for="excellent">Excellent</label>
            <input type="radio" id="scheduling" name="scheduling" value="good">
            <label for="good">Good</label>
            <input type="radio" id="scheduling" name="scheduling" value="fair">
            <label for="fair">Fair</label>
            <input type="radio" id="scheduling" name="scheduling" value="poor">
            <label for="poor">Poor</label>
            
            
        </div><br>
    
            
        <div class="col-md-12">
            <label  >Were you satisfied with the waiting time before your appointment?</label>
            <br> 
            <input type="radio" id="waitingtime" name="waitingtime" value="verysatisfied">
            <label for="verysatisfied">Very Satisfied</label>
            <input type="radio" id="waitingtime" name="waitingtime" value="satisfied">
            <label for="satisfied">Satisfied</label>
            <input type="radio" id="waitingtime" name="waitingtime" value="neutral">
            <label for="neutral">Neutral</label>
            <input type="radio" id="waitingtime" name="waitingtime" value="unsatisfied">
            <label for="unsatisfied">Unsatisfied</label>
            <input type="radio" id="waitingtime" name="waitingtime" value="unsatisfied">
            <label for="veryunsatisfied">Very Unsatisfied</label>
            
        </div><br>


        <!-- Communication -->
        <div class="col-md-12">
            <h5>Communication :</h5><br>
            <label>How clear was the doctor in explaining your condition and the treatment options?</label><br>
            
            <input type="radio" id="explanation" name="explanation" value="veryclear">
            <label for="veryclear">Very Clear</label>
            <input type="radio" id="explanation" name="explanation" value="clear">
            <label for="clear">Clear</label>
            <input type="radio" id="explanation" name="explanation" value="somewhatclear">
            <label for="somewhatclear">Somewhat Clear</label>
            <input type="radio" id="explanation" name="explanation" value="notclear">
            <label for="notclear">Not Clear</label>
            
        </div><br>



        <div class="col-md-12">
            <label>How would you rate the doctors attentiveness to your concerns and questions?</label><br>
               
            <input type="radio" id="attentiveness" name="attentiveness" value="excellent">
            <label for="excellent">Excellent</label>
            <input type="radio" id="attentiveness" name="attentiveness" value="good">
            <label for="good">Good</label>
            <input type="radio" id="attentiveness" name="attentiveness" value="fair">
            <label for="fair">Fair</label>
            <input type="radio" id="attentiveness" name="attentiveness" value="poor">
            <label for="poor">Poor</label>   
               
        </div><br>

        <!-- Treatment Experience -->
        <div class="col-md-12">
            <h5>Treatment Experience :</h5><br>
            <label>How satisfied are you with the treatment provided?</label><br>
            
            <input type="radio" id="treatment" name="treatment" value="verysatisfied">
            <label for="verysatisfied">Very Satisfied</label>
            <input type="radio" id="treatment" name="treatment" value="satisfied">
            <label for="satisfied">Satisfied</label>
            <input type="radio" id="treatment" name="treatment" value="neutral">
            <label for="neutral">Neutral</label>
            <input type="radio" id="treatment" name="treatment" value="unsatisfied">
            <label for="unsatisfied">Unsatisfied</label>
            <input type="radio" id="treatment" name="treatment" value="veryunsatisfied">
            <label for="veryunsatisfied">Very Unsatisfied</label>
         </div><br>
         
        
        <div class="col-md-12">
            <label>Did you feel that the treatment plan was explained thoroughly?</label><br>
            
            <input type="radio" id="treatmentplan" name="treatmentplan" value="yes">
            <label for="yes"> Yes</label>
            <input type="radio" id="treatmentplan" name="treatmentplan" value="no">
            <label for="no">No</label>
            <input type="radio" id="treatmentplan" name="treatmentplan" value="partially">
            <label for="partially">Partially</label>
           
        </div><br>

        <div class="col-md-12">
            <label>How would you rate the overall quality of care you received?</label><br>
          
            <input type="radio" id="qualityofcare" name="qualityofcare" value="excellent">
            <label for="excellent">Excellent</label>
            <input type="radio" id="qualityofcare" name="qualityofcare" value="good">
            <label for="good">Good</label>
            <input type="radio" id="qualityofcare" name="qualityofcare" value="fair">
            <label for="fair">Fair</label>
            <input type="radio" id="qualityofcare" name="qualityofcare" value="poor">
            <label for="poor">Poor</label>
          
        </div><br>

        <!-- Facilities and Staff -->
        <div class="col-md-12" >
            <h5>Facilities and Staff :</h5><br>
            <label>How would you rate the cleanliness and comfort of the diagnostic center?</label><br>
            
            <input type="radio" id="cleanliness" name="cleanliness" value="excellent">
            <label for="excellent">Excellent</label>
            <input type="radio" id="cleanliness" name="cleanliness" value="good">
            <label for="good">Good</label>
            <input type="radio" id="cleanliness" name="cleanliness" value="fair">
            <label for="fair">Fair</label>
            <input type="radio" id="cleanliness" name="cleanliness" value="poor">
            <label for="poor">Poor</label>
            
        </div><br>

        <div class="col-md-12">
            <label>How helpful and courteous were the staff members?</label><br>
            
            <input type="radio" id ="staffbehaviour" name="staffbehaviour" value="veryhelpful">
            <label for="veryhelpful">Very Helpful</label>
            <input type="radio" id ="staffbehaviour" name="staffbehaviour" value="helpful">
            <label for="helpful">Helpful</label>
            <input type="radio" id ="staffbehaviour" name="staffbehaviour" value="neutral">
            <label for="neutral">Neutral</label>
            <input type="radio" id ="staffbehaviour" name="staffbehaviour" value="unhelpful">
            <label for="unhelpful">Unhelpful</label>
            <input type="radio" id ="staffbehaviour" name="staffbehaviour" value="veryunhelpful">
            <label for="veryunhelpful">Very Unhelpful</label>
            
        </div><br>

        <!-- Overall Experience -->
        <div class="col-md-12">
            <h5>Overall Experience :</h5><br>
            <label>How likely are you to recommend our diagnostic center to others?</label><br>
            
            <input type="radio" id="recommendation" name="recommendation" value="verylikely">
            <label for="verylikely">Very Likely</label>
            <input type="radio" id="recommendation" name="recommendation" value="likely">
            <label for="likely">Likely</label>
            <input type="radio" id="recommendation" name="recommendation" value="neutral">
            <label for="neutral">Neutral</label>
            <input type="radio" id="recommendation" name="recommendation" value="unlikely">
            <label for="unlikely">Unlikely</label>
            <input type="radio" id="recommendation" name="recommendation" value="veryunlikely">
            <label for="veryunlikely">Very Unlikely</label>
            
        </div><br>

        <!-- Additional Comments -->
        <div class="col-md-12">
            <h5>Additional Comments :</h5>
             <textarea class="form-control" id="additionalnotes" name="additionalnotes" value="{myresult['additionalnotes']}" placeholder="Please provide any additional comments or suggestions that could help us improve our services." rows="4"></textarea>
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
