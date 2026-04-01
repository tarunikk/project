from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Post
from django.views.decorators.csrf import csrf_exempt

@login_required
def deleteView(request, postid):
    # Confirm that the user requesting a deletion is the author of the post before deleting it
    # try:
    #   p = Post.objects.get(pk=request.POST.get('id'))
    #   if p.author == request.user:
    #       p.delete()
    # except Post.DoesNotExist:
    #    pass
    # return redirect('/')

    try:
        p = Post.objects.get(pk=postid)
        p.delete()
    except Post.DoesNotExist:
        pass
    return redirect('/')

@login_required
# Removing CSRF exemption will protect against CSRF attacks
@csrf_exempt
def addView(request):
	Post.objects.create(author=request.user, content=request.POST.get('content'))
	return redirect('/')

@login_required
def homePageView(request):
    username = request.user.username
    posts = Post.objects.all().order_by('-created_at')[:10]
    return render(request, 'webapp/index.html', {'username': username, 'posts': posts})