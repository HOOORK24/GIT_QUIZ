from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseRedirect, HttpResponsePermanentRedirect
from django.urls import reverse
from django.shortcuts import render, get_object_or_404
from .models import Test, Category, TagTest, UploadFiles
from .forms import AddTestForm, UploadFileForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView
from .utils import DataMixin
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.decorators import permission_required



@login_required
def about(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            fp = UploadFiles(file=form.cleaned_data['file'])
            fp.save()
    else:
        form = UploadFileForm()

    return render(request, 'quiz/about.html', {'title': 'О сайте', 'menu': menu, 'form': form})


menu = [
    {'title': "О сайте", 'url_name': 'about'},
    {'title': "Добавить тест", 'url_name': 'add_test'},
    {'title': "AI-помощник", 'url_name': 'gpt_page'},
    {'title': "Войти", 'url_name': 'login'},
]

def index(request):
    posts = Test.published.all()
    data = {
        'title': 'Quiz-сервис',
        'menu': menu,
        'posts': posts,
        'cat_selected': 0,
    }
    return render(request, 'quiz/index.html', context=data)


import uuid


def handle_uploaded_file(f):
    name = f.name
    ext = ''

    if '.' in name:
        ext = name[name.rindex('.'):]
        name = name[:name.rindex('.')]

    suffix = str(uuid.uuid4())
    with open(f"uploads/{name}_{suffix}{ext}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)



def tests_list(request):
    return HttpResponse("<h1>Список доступных тестов</h1>")

def categories(request, cat_id):
    return HttpResponse(f"<h1>Статьи по категориям</h1><p>id: {cat_id}</p>")

def categories_by_slug(request, cat_slug):
    if request.GET:
        print(request.GET)
    return HttpResponse(f"<h1>Статьи по категориям</h1><p>slug: {cat_slug}</p>")

def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена</h1>')


def archive(request, year):
    if year > 2026:
        return redirect('home', permanent=True)
    return HttpResponse(f"<h1>Архив по годам</h1><p>{year}</p>")

def some_view(request):
    url_redirect = reverse('cats', args=('music',))
    return redirect(url_redirect)


@permission_required(perm='quiz.view_test', raise_exception=True)
def contact(request):
    return HttpResponse("Обратная связь")

def login(request):
    return HttpResponse("Авторизация")


def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    posts = Test.published.filter(cat=category)
    data = {
        'title': f'Категория: {category.name}',
        'menu': menu,
        'posts': posts,
        'cat_selected': category.pk,
    }
    return render(request, 'quiz/index.html', context=data)

def show_test(request, test_slug):
    post = get_object_or_404(Test, slug=test_slug)
    data = {
        'title': post.title,
        'menu': menu,
        'post': post,
    }
    return render(request, 'quiz/test_detail.html', context=data)


def show_tag_testlist(request, tag_slug):
    tag = get_object_or_404(TagTest, slug=tag_slug)
    posts = tag.tests.filter(is_published=Test.Status.PUBLISHED)

    data = {
        'title': f'Тег: {tag.tag}',
        'menu': menu,
        'posts': posts,
        'cat_selected': None,
    }
    return render(request, 'quiz/index.html', context=data)





class AddTest(PermissionRequiredMixin, LoginRequiredMixin, DataMixin, CreateView):
    permission_required = 'quiz.add_test'
    login_url = '/users/login/'
    model = Test
    form_class = AddTestForm
    template_name = 'quiz/add_test.html'
    title_page = 'Добавление теста'

    def form_valid(self, form):
        test = form.save(commit=False)
        test.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('home')




from django.shortcuts import render
from django.conf import settings

def map_view(request):

    context = {
        'api_key': settings.YANDEX_MAPS_API_KEY,
        'title': 'Где нас найти'
    }
    return render(request, 'quiz/map.html', context)


from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
import json
from .yandex_gpt import get_yandex_gpt_response


def gpt_page(request):
    data = {
        'title': 'AI-помощник',
        'menu': menu,
    }
    return render(request, 'quiz/gpt.html', context=data)




@csrf_exempt
@require_http_methods(["POST"])
def gpt_api(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '')

        if not user_message:
            return JsonResponse({'error': 'Пустой запрос'}, status=400)

        # Получаем ответ от YandexGPT
        response = get_yandex_gpt_response(user_message)

        if response and not response.startswith('Ошибка'):
            return JsonResponse({'response': response})
        else:
            return JsonResponse({'error': response or 'Ошибка получения ответа'}, status=500)

    except json.JSONDecodeError:
        return JsonResponse({'error': 'Неверный формат запроса'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
