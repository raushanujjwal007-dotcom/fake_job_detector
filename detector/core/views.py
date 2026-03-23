from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import JobCheck
from .analyzer import analyze_job
import json

@csrf_exempt
def check_job(request):

    
    if request.method == 'POST':
        data = json.loads(request.body)
        job_text = data['job_text']
        analysis = analyze_job(job_text)
        JobCheck.objects.create(
            job_text=job_text,
            result=analysis['result'],
            confidence_score=analysis['confidence_score'],
            reasons=analysis['reasons']
        )
        return JsonResponse(analysis)