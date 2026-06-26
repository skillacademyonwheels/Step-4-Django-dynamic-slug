from django.http import HttpResponse,HttpResponseNotFound

## Course Texts
course_texts = {
    "python": "I am student courses for Python",
    "django": "I am student courses for Django",
    "javascript": "I am student courses for JavaScript"
 }


# Create your views here.

def student_dashboard(request):
    return HttpResponse("I am student dashboard")

def student_courses(request, course_slug):
  try:
    course_txt = course_texts[course_slug]
    return HttpResponse(course_txt)
  except KeyError:
    return HttpResponseNotFound("Course not found")

def student_courses_id(request, course_id):
    if course_id == 1:
       course_txt = course_texts["python"]
    elif course_id == 2:
       course_txt = course_texts["django"]
    elif course_id == 3:
       course_txt = course_texts["javascript"]
    else:
        #   return HttpResponseNotFound("Course not found")
        course_txt = f"Course not found for ID {course_id}"
    return HttpResponse(course_txt)

def student_profile(request):
    return HttpResponse("I am student profile")
