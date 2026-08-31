from django.http import HttpResponse


def test_sos(request):
    return HttpResponse('<h1>abc</h1>')

def home(request):
    return HttpResponse('<h1>Welcome to Home Page</h1>')

def about(request):
    return HttpResponse("""
        <div class="card">
            

            <h2>Amit Singh</h2>
            <p>Web Developer | Python Learner</p>

            <div class="skills">
                <span>HTML</span><br>
                <span>CSS</span><br>
                <span>Python</span><br>
            </div>

            <button>Contact Me</button>
        </div>
    """)