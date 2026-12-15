#!C:/Python312/python.exe
import header
print (header.homehtml)
print('''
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
            <br><center><h2>Doctor Receipt Form</h2></center><br>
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
                                <form action="receiptdoctorbackend.py" class="tab-wizard wizard-circle" method="post" enctype="multipart/form-data">
                                    <!-- Step 1 -->
                                    <h6>Personal Information</h6>
                                    <section>
                                       <div class="col-md-12">

             <div class="row">
                <div class="col-md-6">
                <label for="patientName">Patient Full Name</label>
                <input type="text" class="form-control" id="patientname" name="patientname" placeholder="Enter Patient Full Name" required>
                </div>
                
                <div class="col-md-6">
                <label for="address">Address</label>
                <input type="text" class="form-control" id="address" name="address" placeholder="Enter Address" required>
                </div>
                </div>
            </div><br>
                
            <div class="col-md-12">
            <div class="row">
                <div class="col-md-4">
                <label for="dateofbirth">Date of Birth</label>
                <input type="date" class="form-control" id="dateofbirth" name="dateofbirth" required>
                </div>
                
                <div class="col-md-4">
                <label for="age">Patient Age</label>
                <input type="number" class="form-control" id="age" name="age" placeholder="Enter Patient Age" required>
                </div>
                
                <div class="col-md-4">
                <label for="phonenumber">Phone Number</label>
                <input type="tel" class="form-control" id="phonenumber" name="phonenumber" placeholder="Enter Phone No" required>
                </div>
            </div>
            </div><br><br>
            
            <div class="col-md-12">
            <h5>Visit Information</h5><br>
            <div class="row">
                <div class="col-md-4">
                <label for="visitdate">Date of Visit</label>
                <input type="date" class="form-control" id="visitdate" name="visitdate" required>
                </div>
                
                <div class="col-md-4">
                <label for="doctorname">Doctor Name</label>
                <input type="text" class="form-control" id="doctorname" name="doctorname" placeholder="Enter Doctor Name" required>
                </div>
                
                <div class="col-md-4">
                <label for="appointmenttime">Appointment Time</label>
                <input type="time" class="form-control" id="appointmenttime" name="appointmenttime" required>
                </div>
            </div>
            </div><br><br>
            
        
          
                                    </section>
                                    
                                    <!-- Step 2 -->
                                    <h6>Other Information</h6>
                                    <section>
                                     <div class="col-md-12">
                <h5>Medicine For Patient</h5>
                <label for="medicine">Description:</label>
                <textarea class="form-control" id="medicine" name="medicine" placeholder="Medicine priscription for Patient Type here....." rows="4" required></textarea>
            </div><br><br>
            
            <div class="col-md-12">
            <h5>Payment Details</h5><br>
            <div class="row">
            <div class="col-md-4">
                <label for="paymentmethod">Payment Method:</label>
                <select class="form-control" id="paymentmethod" name="paymentmethod" required>
                    <option value="Cash">Please Mention</option>
                    <option value="Cash">Cash</option>
                    <option value="Credit Card">Credit Card</option>
                    <option value="Debit Card">Debit Card</option>
                    <option value="Check">Check</option>
                </select>
                </div>

                <div class="col-md-4">
                <label for="amountpaid">Amount Paid:</label>
                <input type="text" class="form-control" id="amountpaid" placeholder="Enter Amount" name="amountpaid" required>
                </div>

                <div class="col-md-4">
                <label for="transactionId">Transaction ID:</label>
                <input type="text" class="form-control" id="transactionId" placeholder="Mention Transaction ID" name="transactionId">
                </div>
            </div>
            </div><br><br>

            <div class="col-md-12">
                <h5>Additional Notes For Patient</h5>
                <textarea class="form-control" id="additionalnotes" name="additionalnotes" placeholder="Additional suggetion for Patient type here....." rows="4"></textarea>
            </div><br>
                                       
                                    </section>
                                    
                                    
                                </form>
                            </div>
                        </div>
                    </div>
                    
                </div>
                
            </div>
           
        </div>
       
    </div>
    
    
 
            </div>
        
    <footer class="footer text-center">All Rights Reserved by <a href="https://wolfox.in">Wolfox Services Pvt.Ltd.</a></footer>
        
    </div>
   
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
    <script src="../../dist/js/custom.js"></script>
    <script src="../../assets/libs/jquery-steps/build/jquery.steps.min.js"></script>
    <script src="../../assets/libs/jquery-validation/dist/jquery.validate.min.js"></script>
  <script>
  $(".tab-wizard").steps({
      headerTag: "h6",
      bodyTag: "section",
      transitionEffect: "fade",
      titleTemplate: '<span class="step">#index#</span> #title#',
      labels: {
          finish: "Submit"
      },
      onFinished: function(event, currentIndex) {
          $("form").submit();
      }
  });
</script>
</body>
</html>
      ''')