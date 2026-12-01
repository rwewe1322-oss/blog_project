from django.shortcuts import render,redirect
from .models import Post
from .forms import PostForm
from django.http import HttpResponse
from django.core.paginator import Paginator

def post_list(request):
    all_p = Post.objects.all().order_by('-id') # Сначала новые
    paginator = Paginator(all_p, 5) # По 5 постов на страницу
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
