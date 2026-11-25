from django import forms
from .models import Test, Category, TagTest, Certificate
from django.core.exceptions import ValidationError

class UploadFileForm(forms.Form):
    file = forms.ImageField(label="Изображение")

class UploadFileForm(forms.Form):
    file = forms.FileField(label="Файл")

class AddTestForm(forms.ModelForm):
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Категория не выбрана",
        label="Категория"
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=TagTest.objects.all(),
        required=False,
        label="Теги"
    )
    certificate = forms.ModelChoiceField(
        queryset=Certificate.objects.all(),
        required=False,
        empty_label="Сертификат не выбран",
        label="Сертификат"
    )

    def clean_title(self):
        title = self.cleaned_data['title']
        ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "
        for char in title:
            if char not in ALLOWED_CHARS:
                raise ValidationError(
                    f'Используйте только русские буквы, цифры, дефис и пробел.'
                )

        if len(title) > 100:
            raise ValidationError('Длина заголовка не должна превышать 100 символов.')

        if len(title) < 3:
            raise ValidationError('Заголовок должен содержать минимум 3 символа.')

        return title

    class Meta:
        model = Test
        fields = ['title', 'slug', 'content', 'photo', 'is_published', 'cat', 'tags', 'certificate']
        labels = {'slug': 'URL'}
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'cols': 50, 'rows': 5}),
        }