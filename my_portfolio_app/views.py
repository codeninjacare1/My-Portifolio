import os

from django.conf import settings
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactForm
from .models import (
    ContactMessage,
    Experience,
    Profile,
    Project,
    Skill,
    Tag,
    Testimonial,
)


def _get_profile():
    return Profile.objects.first()


def home(request):
    profile = _get_profile()
    projects = Project.objects.filter(status=Project.Status.PUBLISHED).order_by(
        "position", "-created_at"
    )[:6]
    skills = Skill.objects.all()[:12]
    experiences = Experience.objects.all().order_by("-start_date")[:4]
    testimonials = Testimonial.objects.all()[:3]
    return render(
        request,
        "my_portfolio_app/home.html",
        {
            "profile": profile,
            "projects": projects,
            "skills": skills,
            "experiences": experiences,
            "testimonials": testimonials,
        },
    )


def about(request):
    profile = _get_profile()
    experiences = Experience.objects.all().order_by("-start_date")
    testimonials = Testimonial.objects.all()
    return render(
        request,
        "my_portfolio_app/about.html",
        {"profile": profile, "experiences": experiences, "testimonials": testimonials},
    )


def projects(request):
    tag_slug = request.GET.get("tag")
    project_qs = Project.objects.filter(status=Project.Status.PUBLISHED)

    if tag_slug:
        project_qs = project_qs.filter(tags__slug=tag_slug).distinct()

    project_qs = project_qs.order_by("position", "-created_at")

    paginator = Paginator(project_qs, 6)
    page_obj = paginator.get_page(request.GET.get("page", 1))

    tags = Tag.objects.all().order_by("name")

    return render(
        request,
        "my_portfolio_app/projects_list.html",
        {"profile": _get_profile(), "page_obj": page_obj, "tags": tags, "tag_slug": tag_slug},
    )


def project_detail(request, slug: str):
    project = get_object_or_404(Project, slug=slug, status=Project.Status.PUBLISHED)
    return render(request, "my_portfolio_app/project_detail.html", {"profile": _get_profile(), "project": project})


def skills(request):
    return render(
        request,
        "my_portfolio_app/skills.html",
        {"profile": _get_profile(), "skills": Skill.objects.all()},
    )


def experience(request):
    return render(
        request,
        "my_portfolio_app/experience.html",
        {"profile": _get_profile(), "experiences": Experience.objects.all()},
    )


def contact(request):
    profile = _get_profile()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            cleaned = form.cleaned_data
            contact_message = ContactMessage.objects.create(
                name=cleaned["name"],
                email=cleaned["email"],
                subject=cleaned["subject"],
                message=cleaned["message"],
                status=ContactMessage.Status.PENDING,
            )

            subject = f"[Portfolio] {cleaned['subject']}"
            body = (
                f"Name: {cleaned['name']}\n"
                f"Email: {cleaned['email']}\n\n"
                f"Message:\n{cleaned['message']}\n"
            )

            try:
                send_mail(
                    subject=subject,
                    message=body,
                    # SMTP backends usually require a verified "from" address.
                    # Use configured sender email instead of the visitor's email.
                    from_email=getattr(settings, "DEFAULT_FROM_EMAIL", settings.CONTACT_TO_EMAIL),
                    recipient_list=[settings.CONTACT_TO_EMAIL],
                    fail_silently=False,
                )
                contact_message.status = ContactMessage.Status.SENT
            except Exception:
                contact_message.status = ContactMessage.Status.FAILED

            contact_message.save(update_fields=["status"])

            return redirect("contact_success")
    else:
        form = ContactForm()

    return render(request, "my_portfolio_app/contact.html", {"profile": profile, "form": form})


def contact_success(request):
    return render(request, "my_portfolio_app/contact_success.html", {"profile": _get_profile()})


def resume(request):
    profile = _get_profile()
    if not profile or not profile.cv:
        raise Http404("Resume not found.")

    # Serve as a download attachment.
    file_handle = profile.cv.open("rb")
    filename = os.path.basename(profile.cv.name)
    response = FileResponse(file_handle, as_attachment=True, filename=filename)
    return response
