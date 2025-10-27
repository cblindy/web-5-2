from django.http import HttpResponse, JsonResponse
from datetime import datetime


def index(request):
	return HttpResponse("Главная страница")


def about(request):
	return HttpResponse("О нас: мы изучаем Django")


def greeting(request, name):
	return HttpResponse(f"Привет, {name}!")


def time_view(request):
	now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
	return HttpResponse(f"Текущее время: {now}")


def user_profile(request, user_id):
	return JsonResponse({"id": user_id, "name": f"User {user_id}"})


def contact(request):
	if request.method == "POST":
		name = request.POST.get("name", "Неизвестно")
		email = request.POST.get("email", "Не указан")
		message = request.POST.get("message", "Пусто")
		return HttpResponse(f"Сообщение от {name} ({email}): {message}")
	return HttpResponse("Форма обратной связи (GET)")


def blog(request):
	posts = ["Первый пост", "Второй пост", "Третий пост"]
	return HttpResponse("<br>".join(posts))


def blog_post(request, post_id):
	return HttpResponse(f"Детали поста {post_id}")
