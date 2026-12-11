"""Страницы со статическим контентом и обработчики ошибок."""
from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views.generic import TemplateView


class AboutPageView(TemplateView):
    """Страница «О проекте»."""

    template_name = 'pages/about.html'


class RulesPageView(TemplateView):
    """Страница «Правила»."""

    template_name = 'pages/rules.html'


def page_not_found(request, exception):
    """Обработчик ошибки 404."""
    return render(request, 'pages/404.html', status=404)


def server_error(request):
    """Обработчик ошибки 500."""
    return render(request, 'pages/500.html', status=500)


def csrf_failure(request, reason=''):
    """Обработчик ошибки CSRF-токена (403)."""
    return HttpResponse(render_to_string('pages/403csrf.html'), status=403)
