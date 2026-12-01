from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Post
from .forms import PostForm
from django.http import HttpResponse

def post_list(request):
    all_p = Post.objects.all().order_by('-id') 
    paginator = Paginator(all_p, 5) 
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'post_list.html', {'page_obj': page_obj})

def add_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/posts/')
        else:
            return HttpResponse('Ошибка')
    else:
        form = PostForm()
    return render(request,'add_post.html',{'form':form})
def home(request):
    return render(request,'home.html')
def delete_post(request, post_id):
    post = Post.objects.get(id=post_id)
    post.delete()
    return redirect('/posts/')
