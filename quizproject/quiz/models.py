from django.db import models
from unidecode import unidecode
from django.urls import reverse
from django.template.defaultfilters import slugify
from django.contrib.auth import get_user_model

class UploadFiles(models.Model):
    file = models.FileField(upload_to='uploads_model')

class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=Test.Status.PUBLISHED)


class Test(models.Model):
    class Status(models.IntegerChoices):
        DRAFT = 0, 'Черновик'
        PUBLISHED = 1, 'Опубликовано'

    photo = models.ImageField(
        upload_to="photos/%Y/%m/%d/",
        default=None,
        blank=True,
        null=True,
        verbose_name="Фото"
    )
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    content = models.TextField(blank=True, verbose_name="Текст теста")
    slug = models.SlugField(max_length=255, db_index=True, unique=True, verbose_name="URL")
    time_create = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    time_update = models.DateTimeField(auto_now=True, verbose_name="Время изменения")
    is_published = models.IntegerField(choices=Status.choices, default=Status.DRAFT, verbose_name="Статус")
    cat = models.ForeignKey('Category', on_delete=models.PROTECT, related_name='tests', verbose_name="Категория")

    tags = models.ManyToManyField('TagTest', blank=True, related_name='tests', verbose_name="Теги")

    certificate = models.OneToOneField(
        'Certificate',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='test',
        verbose_name="Сертификат"
    )
    author = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        related_name='tests',
        null=True,
        default=None,
        verbose_name="Автор"
    )

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        verbose_name = 'Тест'
        verbose_name_plural = 'Тесты'
        ordering = ['-time_create']
        indexes = [
            models.Index(fields=['-time_create']),
        ]

    def get_absolute_url(self):
        return reverse('test', kwargs={'test_slug': self.slug})

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name="Название категории")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def get_absolute_url(self):
        return reverse('category', kwargs={'cat_slug': self.slug})

    def __str__(self):
        return self.name


class TagTest(models.Model):
    tag = models.CharField(max_length=100, db_index=True, verbose_name="Название тега")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def get_absolute_url(self):
        return reverse('tag', kwargs={'tag_slug': self.slug})

    def __str__(self):
        return self.tag


class Certificate(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название сертификата")
    description = models.TextField(blank=True, verbose_name="Описание")
    template = models.TextField(verbose_name="Шаблон сертификата")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = 'Сертификат'
        verbose_name_plural = 'Сертификаты'

    def __str__(self):
        return self.title