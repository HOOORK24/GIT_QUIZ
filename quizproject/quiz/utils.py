from .models import Category


class DataMixin:
    def get_user_context(self, **kwargs):
        context = kwargs
        categories = Category.objects.all()
        context['categories'] = categories
        return context



menu = [
    {'title': "О сайте", 'url_name': 'about'},
    {'title': "Добавить тест", 'url_name': 'add_test'},
    {'title': "Обратная связь", 'url_name': 'contact'},
]