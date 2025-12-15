from datetime import datetime

from django.http import Http404
from django.shortcuts import get_object_or_404, render

from blog.models import Category, Post


categories = ['travel', 'not-my-day']


def index(request):
    """View function for the main page of the blog."""
    post_list = Post.objects.select_related('category').filter(
        is_published=True,
        pub_date__lte=datetime.now(),
        category__is_published=True
    ).order_by('-pub_date')[:5]
    
    context = {
        'post_list': post_list
    }
    return render(request, 'blog/index.html', context)



def post_detail(request, id):
    """View function for the post detail page."""
    post = get_object_or_404(
        Post.objects.select_related('category', 'author'),
        pk=id,
        is_published=True,
        pub_date__lte=datetime.now(),
        category__is_published=True
    )
    
    context = {
        'post': post
    }
    return render(request, 'blog/detail.html', context)



def category_posts(request, category_slug):
    """View function for the category page."""
    category = get_object_or_404(Category, slug=category_slug)
    
    if not category.is_published:
        raise Http404
        
    post_list = Post.objects.select_related('category').filter(
        is_published=True,
        pub_date__lte=datetime.now(),
        category=category
    )
    
    context = {
        'category': category,
        'post_list': post_list
    }
    return render(request, 'blog/category.html', context)

