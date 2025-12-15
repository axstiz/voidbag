from django.shortcuts import render, get_object_or_404
from django.http import Http404
from datetime import datetime


from blog.models import Category, Post

categories = ['travel', 'not-my-day']


def index(request):
    context = {'post_list': Post.objects.select_related('category')
    .filter(is_published=True, pub_date__lte=datetime.now(), category__is_published=True).order_by('pub_date')[:5]}
    if len(context['post_list']) == 0:
        raise Http404
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    context = {'post': get_object_or_404(Post.objects.select_related('category','author'), pk=id, is_published=True,
    pub_date__lte=datetime.now(), category__is_published=True)}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    context = {'category': Category.objects.get(slug=category_slug),
        'post_list': Post.objects.select_related('category')
    .filter(is_published=True, pub_date__lte=datetime.now(), category__is_published=True,
            category__slug = category_slug)}
    if len(context['post_list']) == 0:
        raise Http404
    return render(request, 'blog/category.html', context)
