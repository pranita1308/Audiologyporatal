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
            <br><center><h2>Doctor Leave Form</h2></center><br>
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
                                <form action="leavebackend.py" class="tab-wizard wizard-circle" method="post" enctype="multipart/form-data">
                                    <!-- Step 1 -->
                                    <h6>Personal Information</h6>
                                    <section>
                                       <div class="col-md-12">
               <div class="row">
                  <div class="col-md-4">
                     <label for="firstName">First Name</label>
                     <input type="text" class="form-control" id="fname" name="fname" placeholder="Enter First Name" required>
                 </div>
                 
                  <div class="col-md-4">
                     <label for="middleName">Middle Name</label>
                     <input type="text" class="form-control" id="mname" name="mname" placeholder="Enter Middle Name" required>
                  </div>
                  
                  <div class="col-md-4">
                      <label for="lastName">Last Name</label>
                      <input type="text" class="form-control" id="lname" name="lname" placeholder="Enter Last Name" required>
                  </div>
              </div>
        </div><br>
            
            
            <div class="col-md-12">
                <div class="row">
                  <div class="col-md-4">
                        <label for="specialisation">Specialisation</label><br>
                        <select class="form-control" name="specialisation" id="specialisation" aria-describedby="emailHelp" required>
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
                        <input type="text" class="form-control" id="department" name="department" placeholder="Enter Department" required>
                    </div>
                
                    <div class="col-md-4">
                        <label for="doctorid">Doctor ID</label>
                        <input type="text" class="form-control" id="doctorid" name="doctorid" placeholder="Enter ID No" required>
                    </div>
                </div>
          </div><br><br>
        
           <div class="col-md-12">
                <h5>Emergency contact on leave</h5><br>
                <div class="row">
                     <div class="col-md-6">
                        <label for="mobno">Mobile Number</label>
                        <input type="tel" class="form-control" id="mobno" name="mobno" placeholder="Enter Mobile No" required>
                    </div>
                    <div class="col-md-6">
                        <label for="email">Email</label>
                        <input type="email" class="form-control" id="email" name="email" placeholder="Enter Email ID" required>
                    </div>
               </div>
          </div><br><br>
                                    </section>
                                    
                                    <!-- Step 2 -->
                                    <h6>Doctor Leave Information</h6>
                                    <section>
                                       
                                       <div class="col-md-12">
                <h5>Leave Details :</h5>
                <label for="typeofleave">Type of Leave: [Sick Leave / Annual Leave / Personal Leave / Other]</label>
                <input type="text" class="form-control" id="typeofleave" name="typeofleave" placeholder="Name of the colleague covering" required>
            </div><br><br>
        
          
            <div class="col-md-12">
                <label for="specificnote">Reason for Leave:</label>
                <textarea class="form-control" placeholder="Mention perticular reason for leave here......"id="leavereason" name="leavereason" rows="4" required></textarea>
            </div><br>
                
                
            <div class="col-md-12">
                <div class="row">
                    <div class="col-4">
                        <label>Total Number of Days</label>
                        <input type="number" class="form-control" placeholder="Enter Number of Days" id="numberdays" name="numberdays">
                    </div>
                    
                    <div class="col-4">
                        <label>Leave Start Date</label>
                        <input type="date" class="form-control" placeholder="Start Date" id="startdate" name="startdate">
                    </div>
                    
                    <div class="col-4">
                        <label>Leave End Date</label>
                        <input type="date" class="form-control" placeholder="End Date" id="endate" name="endate">
                    </div>
                </div>
            </div><br><br>
               
               
            <div class="col-md-12">
                <h5>Coverage During Absence</h5><br>
                <label for="services">Assigned Covering Doctor:</label>
                <input type="text" class="form-control" placeholder="Name of the colleague covering" id="coveringdoctor" name="coveringdoctor">
            </div><br><br>
                
                
            <div class="col-md-12">
               <h5>Contact Information of Covering Doctor</h5><br>
               <div class="row">
                    <div class="col-md-6">
                        <label for="mobile">Mobile Number</label>
                        <input type="tel" class="form-control" id="mobile" name="mobile" placeholder="Enter Mobile No" required>
                    </div>
                    
                    <div class="col-md-6">
                        <label for="emailid">Email</label>
                        <input type="email" class="form-control" id="emailid" name="emailid" placeholder="Enter Email ID" required>
                     </div>
                </div>
            </div><br>
        
            <div class="col-md-12">
                <h5>Brief Details</h5>
                <label for="specificnote">Any specific instructions or notes for the covering doctor:</label>
                <textarea class="form-control" id="additionalnotes" name="additionalnotes"  placeholder="Additional suggetion for Patient type here....." rows="4"></textarea>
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