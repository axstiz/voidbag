from django.shortcuts import render


def about(request):
    return render(request, 'pages/about.html')


def rules(request):
    context = {
        'title': 'Правила сайта',
        'header': 'Правила поведения на сайте',
        'support_email': 'support@blogicum.ru',
        'is_active': True,
    }
    return render(request, 'pages/rules.html', context)
