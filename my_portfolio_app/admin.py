from django.contrib import admin

from .models import (
    ContactMessage,
    Experience,
    Profile,
    Project,
    Skill,
    Tag,
    Testimonial,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "updated_at")
    search_fields = ("name", "email", "headline")


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "position", "created_at", "updated_at")
    list_filter = ("status",)
    search_fields = ("title", "summary", "description", "project_url", "repo_url")
    filter_horizontal = ("tags",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "position")
    list_filter = ("level",)
    search_fields = ("name", "category")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "start_date", "end_date", "position")
    search_fields = ("role", "company", "description")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "created_at")
    search_fields = ("name", "role", "quote")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("name", "email", "subject", "message")
