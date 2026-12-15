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
 
  <!-- Slick Slider  CSS -->
  <link rel="stylesheet" href="plugins/slick-carousel/slick/slick.css">
  <link rel="stylesheet" href="plugins/slick-carousel/slick/slick-theme.css">

  <!-- Main Stylesheet -->
  <link rel="stylesheet" href="css/style.css">
    <style>
        .question-container {
            display: none;
        }
        .question-container.active {
            display: block;
        }
        .btn-container {
            display: flex;
            justify-content: space-between;
            margin-top: 20px;
        }
    </style>
</head>
<body>

<section class="page-title bg-2">
    <div class="overlay"></div>
    <div class="container">
        <div class="row">
            <div class="col-md-12">
                <div class="block text-center">
                    <h1 class="text-capitalize mb-5 text-lg">Quiz</h1>
                    <h5 class="text-white">"Care, compassion, and commitment—where healing truly begins"</h5>
                </div>
            </div>
        </div>
    </div>
</section>

<section class="quiz section">
    <div class="container">
        <div class="row">
            <div class="col-lg-8 offset-lg-2">
                <div class="quiz-wrap mt-5">
                    <h2 class="mb-4 title-color">Assesment Test</h2>
                    <p class="mb-4">Answer the following questions to test your understanding of the topic.</p>
                    <form id="quiz-form" class="quiz-form" method="post" action="quizbackend.py">
                        <div id="question-container">
                            <!-- Question 1 -->
                            <div class="question-container active">
                                <h3 class="form-label">1. What is the capital of France?</h3>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q1" id="q1a" value="Paris" required>
                                    <label class="form-check-label" for="q1a">Paris</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q1" id="q1b" value="London">
                                    <label class="form-check-label" for="q1b">London</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q1" id="q1c" value="Berlin">
                                    <label class="form-check-label" for="q1c">Berlin</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q1" id="q1d" value="Madrid">
                                    <label class="form-check-label" for="q1d">Madrid</label>
                                </div>
                            </div>

                            <!-- Question 2 -->
                            <div class="question-container">
                                <h3 class="form-label">2. Which planet is known as the Red Planet?</h3>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q2" id="q2a" value="Earth" required>
                                    <label class="form-check-label" for="q2a">Earth</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q2" id="q2b" value="Mars">
                                    <label class="form-check-label" for="q2b">Mars</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q2" id="q2c" value="Jupiter">
                                    <label class="form-check-label" for="q2c">Jupiter</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q2" id="q2d" value="Saturn">
                                    <label class="form-check-label" for="q2d">Saturn</label>
                                </div>
                            </div>

                            <!-- Question 3 -->
                            <div class="question-container">
                                <h3 class="form-label">3. What is the chemical symbol for gold?</h3>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q3" id="q3a" value="Au" required>
                                    <label class="form-check-label" for="q3a">Au</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q3" id="q3b" value="Ag">
                                    <label class="form-check-label" for="q3b">Ag</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q3" id="q3c" value="Pb">
                                    <label class="form-check-label" for="q3c">Pb</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q3" id="q3d" value="Fe">
                                    <label class="form-check-label" for="q3d">Fe</label>
                                </div>
                            </div>

                            <!-- Question 4 -->
                            <div class="question-container">
                                <h3 class="form-label">4. Which organ pumps blood throughout the body?</h3>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q4" id="q4a" value="Liver" required>
                                    <label class="form-check-label" for="q4a">Liver</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q4" id="q4b" value="Lungs">
                                    <label class="form-check-label" for="q4b">Lungs</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q4" id="q4c" value="Heart">
                                    <label class="form-check-label" for="q4c">Heart</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q4" id="q4d" value="Kidneys">
                                    <label class="form-check-label" for="q4d">Kidneys</label>
                                </div>
                            </div>

                            <!-- Question 5 -->
                            <div class="question-container">
                                <h3 class="form-label">5. What gas do plants absorb from the atmosphere?</h3>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q5" id="q5a" value="Oxygen" required>
                                    <label class="form-check-label" for="q5a">Oxygen</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q5" id="q5b" value="Carbon Dioxide">
                                    <label class="form-check-label" for="q5b">Carbon Dioxide</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q5" id="q5c" value="Nitrogen">
                                    <label class="form-check-label" for="q5c">Nitrogen</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q5" id="q5d" value="Hydrogen">
                                    <label class="form-check-label" for="q5d">Hydrogen</label>
                                </div>
                            </div>

                            <!-- Question 6 -->
                            <div class="question-container">
                                <h3 class="form-label">6. Which continent is the Sahara Desert located on?</h3>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q6" id="q6a" value="Asia" required>
                                    <label class="form-check-label" for="q6a">Asia</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q6" id="q6b" value="Africa">
                                    <label class="form-check-label" for="q6b">Africa</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q6" id="q6c" value="Australia">
                                    <label class="form-check-label" for="q6c">Australia</label>
                                </div>
                                <div class="form-check">
                                    <input class="form-check-input" type="radio" name="q6" id="q6d" value="South America">
                                    <label class="form-check-label" for="q6d">South America</label>
                                </div>
                            </div>

                        </div>

                        <div class="btn-container">
                            <button type="button" id="prev-btn" class="btn btn-secondary">Previous</button>
                            <button type="button" id="next-btn" class="btn btn-primary">Next</button>
                            <a href ="quizbackend.py"><button type="submit" id="submit-btn" class="btn btn-main btn-round-full" style="display: none;">Submit Quiz</button></a>
                        </div>

                    </form>
                </div>
            </div>
        </div>
    </div>
</section>

<script>
    document.addEventListener('DOMContentLoaded', () => {
        const questions = document.querySelectorAll('.question-container');
        let currentQuestion = 0;

        function showQuestion(index) {
            questions.forEach((question, i) => {
                question.classList.toggle('active', i === index);
            });
            document.getElementById('prev-btn').style.display = index === 0 ? 'none' : 'inline-block';
            document.getElementById('next-btn').style.display = index === questions.length - 1 ? 'none' : 'inline-block';
            document.getElementById('submit-btn').style.display = index === questions.length - 1 ? 'inline-block' : 'none';
        }

        document.getElementById('prev-btn').addEventListener('click', () => {
            if (currentQuestion > 0) {
                currentQuestion--;
                showQuestion(currentQuestion);
            }
        });

        document.getElementById('next-btn').addEventListener('click', () => {
            if (currentQuestion < questions.length - 1) {
                currentQuestion++;
                showQuestion(currentQuestion);
            }
        });

        showQuestion(currentQuestion);
    });
</script>

</body>
</html>
''')

import footer
