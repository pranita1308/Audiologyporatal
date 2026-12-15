#!C:/Python312/python.exe
import os
import http.cookies

# Step 1: Print headers first
print("Content-Type: text/html\n")

# Step 2: Read session cookie
cookies = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
session_id = cookies.get("session_id")
session_valid = False

# Step 3: Check if session file exists
if session_id:
    sid = session_id.value
    session_file = f"sessions/{sid}.txt"
    if os.path.exists(session_file):
        with open(session_file, "r") as f:
            content = f.read().strip()
            if content:
                session_valid = True

# Step 4: If session is not valid, redirect to login
if not session_valid:
    print('''
    <script>
        alert("You must login in first.");
        window.location.href = "home.py";  // Your login page
    </script>
    ''')
    exit()

# Your original code starts here — DO NOT CHANGE ANYTHING BELOW
import header
print (header.homehtml)

print('''
<!DOCTYPE html>
<html lang="zxx">
<head>
  <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
  <meta name="description" content="Orbitor,business,company,agency,modern,bootstrap4,tech,software">
  <meta name="author" content="themefisher.com">

  <title>Medico- Health & Care Hospital</title>

  <!-- Favicon -->
  <link rel="shortcut icon" type="image/x-icon" href="/images/favicon.ico" />

  <!-- bootstrap.min css -->
  <link rel="stylesheet" href="plugins/bootstrap/css/bootstrap.min.css">
  <!-- Icon Font Css -->
  <link rel="stylesheet" href="plugins/icofont/icofont.min.css">
  <!-- Slick Slider  CSS -->
  <link rel="stylesheet" href="plugins/slick-carousel/slick/slick.css">
  <link rel="stylesheet" href="plugins/slick-carousel/slick/slick-theme.css">

  <!-- Main Stylesheet -->
  <link rel="stylesheet" href="css/style.css">
</head>

<body id="top">

<!-- Header is included above from header.py -->

<!-- Slider Start -->

<section class="page-title bg-1">
  <div class="overlay"></div>
  <div class="container">
    <div class="row">
      <div class="col-md-12">
        <div class="block text-center">
          <h1 class="text-capitalize mb-5 text-lg">Specalized All Doctors</h1>
		  <h5 class="text-white">"Care, compassion, and commitment—where healing truly begins"</h5>

          <!-- <ul class="list-inline breadcumb-nav">
            <li class="list-inline-item"><a href="home.py" class="text-white">Home</a></li>
            <li class="list-inline-item"><span class="text-white">/</span></li>
            <li class="list-inline-item"><a href="#" class="text-white-50">All Doctors</a></li>
          </ul> -->
        </div>
      </div>
    </div>
  </div>
</section>


<!-- portfolio -->
<section class="section doctors">
  <div class="container">
  	  <div class="row justify-content-center">
             <div class="col-lg-8 text-center">
                <div class="section-title">
                    <h2>Doctors</h2>
                    <div class="divider mx-auto my-4"></div>
                    <p>Doctors are licensed medical professionals who diagnose, treat, and prevent illnesses.They provide personalized care, guide patients through treatment, and promote overall health</p>
                </div>
            </div>
        </div>

      <div class="col-12 text-center  mb-5">
	        <div class="btn-group btn-group-toggle " data-toggle="buttons">
	          <label class="btn active ">
	            <input type="radio" name="shuffle-filter" value="all" checked="checked" />All Department
	          </label>
	          <label class="btn ">
	            <input type="radio" name="shuffle-filter" value="cat1" />Cardiology
	          </label>
	          <label class="btn">
	            <input type="radio" name="shuffle-filter" value="cat2" />Dental
	          </label>
	          <label class="btn">
	            <input type="radio" name="shuffle-filter" value="cat3" />Neurology
	          </label>
	          <label class="btn">
	            <input type="radio" name="shuffle-filter" value="cat4" />Medicine
	          </label>
	           <label class="btn">
	            <input type="radio" name="shuffle-filter" value="cat5" />Pediatric
	          </label>
	          <label class="btn">
	            <input type="radio" name="shuffle-filter" value="cat6" />Traumatology
	          </label>
	        </div>
      </div>

    <div class="row shuffle-wrapper portfolio-gallery">
      	<div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat1&quot;,&quot;cat2&quot;]">
	      	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
	               <div class="doctor-img">
	               		<img src="images/doctors/doctor1.jpg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
	               </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Thomas Henry</a></h5>
                </div> 
	      	</div>
      	</div>

       <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat2&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor2.jpg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py"></a>Dr.Yuki Tanaka</h5>
                </div> 
	      	</div>
      </div>
	  
	  <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat2&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor3.jpg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Harrision Samuel</a></h5>
                </div> 
	      	</div>
      </div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat3&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor4.jpg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Alexandar James</a></h5>
                </div> 
	      	</div>
      </div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat3&quot;,&quot;cat4&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor22.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Edwa john</a></h5>
                </div> 
	      	</div>
      </div>

      	<div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat5&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor6.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Sakshi Rathod</a></h5>
                </div> 
	      	</div>
      	</div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat6&quot;]">
       		 <div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor7.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Sukanya Rathi</a></h5>
                </div> 
	      	</div>
      </div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat4&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor8.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Priti Yadav</a></h5>
                </div> 
	        </div>
      </div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat5&quot;,&quot;cat6&quot;,&quot;cat1&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor9.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		             </div>
	             </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Harisson Thomas </a></h5>
                </div> 
	      	</div>
      </div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item illustration" data-groups="[&quot;cat2&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor10.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Riya Varma</a></h5>
                </div> 
	      	</div>
        </div>

         <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item" data-groups="[&quot;cat5&quot;,&quot;cat6&quot;,&quot;cat1&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor11.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		            </div>
	            </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Henry Forth</a></h5>
                </div> 
	      	</div>
      </div>

      <div class="col-lg-3 col-sm-6 col-md-6 mb-4 shuffle-item illustration" data-groups="[&quot;cat2&quot;]">
        	<div class="position-relative doctor-inner-box">
		        <div class="doctor-profile">
		        	<div class="doctor-img">
	               		<img src="images/doctors/doctor12.jpeg" alt="doctor-image" class="img-fluid w-100" style="height:270px">
		             </div>
	             </div>
                <div class="content mt-3">
                	<h5 class="mb-0"><a href="doctor-single.py">Dr.Jasmeen Roy</a></h5>
                </div> 
	      	</div>
        </div>
    </div>
  </div>
</section>

<!-- /portfolio -->
<section class="section cta-page col-lg-12">
	<div class="container">
		<div class="row">
			<div class="col-lg-7">
				<div class="cta-content">
					<div class="divider mb-4"></div>
					<h2 class="mb-5 text-lg">We are pleased to offer you the <span class="title-color">chance to have the healthy</span></h2>
					<a href="appoinment.py" class="btn btn-main-2 btn-round-full">Get appoinment<i class="icofont-simple-right  ml-2"></i></a>
				</div>
			</div>
		</div>
	</div>
</section>


</body>
</html>
''')

import footer