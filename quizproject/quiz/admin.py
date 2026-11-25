from django.contrib import admin
from .models import Test, Category, TagTest, Certificate
from django.contrib import messages
from django.contrib.admin import SimpleListFilter
from django.utils.html import mark_safe


class CertificateFilter(SimpleListFilter):
    title = 'Наличие сертификата'
    parameter_name = 'cert_status'

    def lookups(self, request, model_admin):
        return [
            ('with_cert', 'С сертификатом'),
            ('without_cert', 'Без сертификата'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'with_cert':
            return queryset.filter(certificate__isnull=False)
        if self.value() == 'without_cert':
            return queryset.filter(certificate__isnull=True)
        return queryset






@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'time_create', 'post_photo', 'is_published', 'cat', 'brief_info')
    list_display_links = ('id', 'title')
    list_editable = ('is_published', )
    fields = ['title', 'slug', 'content', 'photo', 'post_photo', 'is_published', 'cat', 'tags', 'certificate']
    filter_horizontal = ['tags']
    readonly_fields = ['post_photo']
    save_on_top = True

    ordering = ['-time_create', 'title']
    actions = ['set_published', 'set_draft']
    search_fields = ['title', 'cat__name']
    list_filter = ['cat__name', 'is_published', CertificateFilter]

    @admin.display(description="Изображение")
    def post_photo(self, test: Test):
        if test.photo:
            return mark_safe(f"<img src='{test.photo.url}' width=50>")
        return "Без фото"

    @admin.action(description="Снять с публикации выбранные тесты")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Test.Status.DRAFT)
        self.message_user(request, f"{count} тест(ов) сняты с публикации.", messages.WARNING)

    @admin.display(description="Краткое описание")
    def brief_info(self, test: Test):
        return f"Текст: {len(test.content)} символов."

    @admin.action(description="Опубликовать выбранные тесты")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Test.Status.PUBLISHED)
        self.message_user(request, f"Опубликовано {count} тест(ов).")





@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')

@admin.register(TagTest)
class TagTestAdmin(admin.ModelAdmin):
    list_display = ('id', 'tag', 'slug')
    list_display_links = ('id', 'tag')


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('id', 'title')