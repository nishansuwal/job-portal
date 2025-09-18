import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Job
from .forms import JobForm
from django.contrib.auth.models import User  # Ensure this import exists

# 🔁 Helper function to serialize jobs
def serialize_job(job):
    return {
        'id': job.id,
        'title': job.title,
        'description': job.description,
        'category': job.category,
        'location': job.location,
        'job_type': job.job_type,
        'salary': job.salary,
        'deadline': job.deadline,
        'created_at': job.created_at,
    }

def serialize_jobs(jobs):
    return [serialize_job(job) for job in jobs]

# 📄 GET: List all jobs
def job_list(request):
    jobs = Job.objects.all()
    return JsonResponse(serialize_jobs(jobs), safe=False)

# ➕ POST: Create a job
@csrf_exempt
def create_job(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid HTTP method'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    # Extract recruiter_id
    # recruiter_id = data.get('recruiter_id')
    # if not recruiter_id:
    #     return JsonResponse({'error': 'recruiter_id is required'}, status=400)

    # try:
    #     recruiter = User.objects.get(id=recruiter_id)
    # except User.DoesNotExist:
    #     return JsonResponse({'error': 'Invalid recruiter ID'}, status=400)

    # Populate form using JSON data
    form = JobForm(data)
    if form.is_valid():
        job = form.save(commit=False)
        # job.recruiter = recruiter
        job.save()
        return JsonResponse({'message': 'Job created successfully', 'job': serialize_job(job)}, status=201)
    else:
        return JsonResponse({'error': form.errors}, status=400)