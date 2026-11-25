from django.urls import path, re_path, register_converter
from quiz import views, converters

register_converter(converters.FourDigitYearConverter, "year4")

urlpatterns = [
    path('', views.index, name='home'),
    path('tag/<slug:tag_slug>/', views.show_tag_testlist, name='tag'),
    path('category/<slug:cat_slug>/', views.show_category, name='category'),
    path('addtest/', views.AddTest.as_view(), name='add_test'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('about/', views.about, name='about'),
    path('test/<slug:test_slug>/', views.show_test, name='test'),
    path('tests/', views.tests_list, name='tests'),
    path('cats/<int:cat_id>/', views.categories, name='cats_id'),
    path('cats/<slug:cat_slug>/', views.categories_by_slug, name='cats'),
    path('archive/<year4:year>/', views.archive, name='archive'),
    path('map/', views.map_view, name='map'),
    path('gpt/', views.gpt_page, name='gpt_page'),
    path('gpt-api/', views.gpt_api, name='gpt_api'),

]