from django.shortcuts import render

# Create your views here.

PROFILE = {
    'name': 'Md. Shakil Khan',
    'role': 'Senior Coding Instructor',
    'bio': 'I teach programming to Bangladeshi Young Coders',
    'image': 'portfolio/images/Md. Shakil Khan Photo.png',
    'email': 'mdshakil.khan8032@gmail.com',
    'social_links': [
        {'label': 'YouTube', 'url': 'https://youtube.com/'},
        {'label': 'GitHub', 'url': 'https://github.com/'},
        {'label': 'Instagram', 'url': 'https://instagram.com/'},
    ],
    'skills': ['Python', 'HTML', 'CSS', 'Teamwork'],
    'education': [
        {'title': 'Django Explorer', 'place': 'Dreamers Academy', 'year': '2026'},
        {'title': 'Creative Coder', 'place': 'My Coding Club', 'year': '2025'},
    ],
}

def home(request):
    return render(request, 'portfolio/home.html', {'profile': PROFILE})

def eduction(request):
    return render(request, 'portfolio/eduction.html', {'profile': PROFILE})

def skills(request):
    return render(request, 'portfolio/skills.html', {'profile': PROFILE})

def contact(request):
    return render(request, 'portfolio/contact.html', {'profile': PROFILE})
