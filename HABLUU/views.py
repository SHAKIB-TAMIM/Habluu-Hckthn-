from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .models import StudyTip, MoodEntry, Mission
import requests
import json
import openai

# -------------------------
# Dashboard & Static Pages
# -------------------------

def dashboard(request):
    missions = Mission.objects.all()
    return render(request, 'HABLUU/dashboard.html', {'missions': missions})

def save_cgpa(request):
    return render(request, 'HABLUU/cgpa.html')

def skill(request):
    return render(request, 'HABLUU/skill.html')

def dress(request):
    return render(request, 'HABLUU/dress.html')

def job_search(request):
    return render(request, 'HABLUU/job_search.html')

def run(request):
    return render(request, 'HABLUU/run.html')

def gym(request):
    return render(request, 'HABLUU/gym.html')

def movie_view(request):
    return render(request, 'HABLUU/movie.html')

def fakibaj(request):
    return render(request, 'HABLUU/fakibaj.html')

def fun(request):
    return render(request, 'HABLUU/fun.html')


# -------------------------
# Marathon Mock Data API
# -------------------------

def get_marathon_data(request):
    marathon_data = [
        {
            "eventName": "Campus Marathon 2025",
            "date": "2025-06-15",
            "location": "University Campus",
            "topParticipants": "Maisha Tabassum, Jisan Hyder, Shakib Tamim"
        },
        {
            "eventName": "City Marathon 2025",
            "date": "2025-07-20",
            "location": "Downtown",
            "topParticipants": "Mohammad Sakib, Fazle Sunny, Momtahin Piash"
        },
        {
            "eventName": "Neighborhood Run 2025",
            "date": "2025-08-01",
            "location": "Green Park",
            "topParticipants": "Taaqi, Tahsin Muntasir, Khaled"
        }
    ]
    return JsonResponse(marathon_data, safe=False)


# -------------------------
# Nearby Gym APIs
# -------------------------

def get_nearby_gyms(request):
    lat = request.GET.get('lat', '23.8103')
    lon = request.GET.get('lon', '90.4125')

    url = f"https://csefest.srejon.com/api/v1/gyms?lat={lat}&lon={lon}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return JsonResponse(response.json(), safe=False)
    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": str(e)}, status=500)

def get_nearby_gymbros(request):
    lat = request.GET.get('lat', '23.8103')
    lon = request.GET.get('lon', '90.4125')

    url = f"https://csefest.srejon.com/api/v1/gymbros?lat={lat}&lon={lon}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return JsonResponse(response.json(), safe=False)
    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": str(e)}, status=500)


# -------------------------
# Study Tip Update API
# -------------------------

@csrf_exempt
@login_required
def update_tip_status(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            tip_index = data.get('tip_index')
            is_checked = data.get('is_checked')

            tips = StudyTip.objects.filter(user=request.user)
            if tip_index < 0 or tip_index >= len(tips):
                return JsonResponse({'success': False, 'error': 'Invalid tip index'})

            tip = tips[tip_index]
            tip.is_completed = is_checked
            tip.save()
            return JsonResponse({'success': True})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


# -------------------------
# Mood Tracker & AI Support
# -------------------------

@login_required
def mood_tracker(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            mood = data.get('mood')

            # Use OpenAI API
            openai.api_key = settings.OPENAI_API_KEY
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a compassionate mental health assistant. Provide supportive, empathetic responses to users sharing their mood. Keep responses under 2 sentences."},
                    {"role": "user", "content": f"I'm feeling {mood} today."}
                ],
                temperature=0.7,
                max_tokens=100
            )
            ai_response = response.choices[0].message.content

            # Save to DB
            entry = MoodEntry.objects.create(
                user=request.user,
                mood=mood,
                ai_response=ai_response
            )

            return JsonResponse({
                'status': 'success',
                'ai_response': ai_response,
                'entry_id': entry.id
            })

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

    return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=405)


# -------------------------
# Mood History Page
# -------------------------

@login_required
def mood_history(request):
    entries = MoodEntry.objects.filter(user=request.user).order_by('-timestamp')
    return render(request, 'HABLUU/mood_history.html', {'entries': entries})

@csrf_exempt
def process_mood_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        message = data.get('message', '')

        # Save mood
        MoodEntry.objects.create(mood=message)

        # Dummy AI response logic
        mood_keywords = {
            "sad": "I'm sorry to hear that, Hablu. Want to talk more?",
            "happy": "That's great to hear! Keep it up!",
            "stressed": "Take a deep breath. You've got this!",
            "tired": "Rest is important. Maybe a nap?",
        }

        # Find response
        lower = message.lower()
        response = "Thank you for sharing. Want to hear a joke?"  # default
        for keyword in mood_keywords:
            if keyword in lower:
                response = mood_keywords[keyword]
                break

        return JsonResponse({'reply': response})


def mood_ai_page(request):
    recent_moods = MoodEntry.objects.order_by('-timestamp')[:5]
    return render(request, 'HABLUU/moodai.html', {'recent_moods': recent_moods})

@csrf_exempt
def mood_view(request):
    if request.method == 'POST':
        # handle form submission
        ...
        return JsonResponse({'message': 'Mood submitted!'})
    elif request.method == 'GET':
        return HttpResponse("Mood form should be submitted via POST.")
    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
def wellness_companion(request):
    recent_moods = MoodEntry.objects.order_by('-timestamp')[:5]
    return render(request, 'HABLUU/moodai.html', {'recent_moods': recent_moods})

def generate_ai_reply(message):
    # Simple example AI logic
    if "sad" in message.lower():
        return "I'm sorry to hear that. Want to talk about it?"
    elif "happy" in message.lower():
        return "That's great! Keep smiling :)"
    return "Thanks for sharing how you feel!"
@csrf_exempt
def process_mood_message(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '')

        # Save to DB
        MoodEntry.objects.create(mood=user_message)

        # Return AI-style response
        reply = f"Thanks for sharing! You said: '{user_message}'"
        return JsonResponse({'reply': reply})
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=405)