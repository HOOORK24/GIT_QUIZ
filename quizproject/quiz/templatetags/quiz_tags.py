from django import template
import quiz.views as views
from quiz.models import Category, TagTest
from quiz.utils import menu


register = template.Library()

@register.simple_tag
def get_menu():
    return menu

@register.simple_tag(name='getcats')
def get_categories():
    return views.cats_db



@register.inclusion_tag('quiz/list_categories.html')
def show_categories(cat_selected=0):
    cats = Category.objects.all()
    return {"cats": cats, "cat_selected": cat_selected}


@register.inclusion_tag('quiz/list_tags.html')
def show_all_tags():
    return {"tags": TagTest.objects.all()}