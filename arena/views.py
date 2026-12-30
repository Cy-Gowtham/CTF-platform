from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.db.models import Sum, Count, Max
from django.utils import timezone
from django.http import FileResponse
from .models import Challenge, Progress, User

def register(request):
    form = UserCreationForm(request.POST if request.method=='POST' else None)
    if request.method=='POST' and form.is_valid():
        login(request,form.save())
        return redirect('/')
    return render(request,'auth.html',dict(form=form,signup=True))

def download(request,pk):
    c = get_object_or_404(Challenge,pk=pk)
    return FileResponse(c.archive.open('rb'),as_attachment=True)

@transaction.atomic
def home(request,pk=None):
    challenges = Challenge.objects.order_by('pk')
    c = get_object_or_404(challenges,pk=pk) if pk else challenges.first()
    if not c:
        return render(request,'home.html')
    p = Progress()
    if request.user.is_authenticated:
        p,_ = Progress.objects.select_for_update().get_or_create(user=request.user,challenge=c)
    pts = max(0,c.points-sum(cost for cost,_ in c.hints[:p.opened]))
    if request.method=='POST':
        if not request.user.is_authenticated:
            return redirect('/login/?next='+request.path)
        if not p.solved:
            if request.POST.get('hint')==str(p.opened) and p.opened<len(c.hints):
                p.opened+=1
            elif request.POST.get('flag','').strip():
                p.attempts+=1
                if request.POST['flag'].strip()==c.flag:
                    p.score,p.solved=pts,timezone.now()
                    messages.success(request,f'Correct flag! You earned {pts} points.')
                else:
                    messages.error(request,'Incorrect flag. Check the spelling and try again.')
            p.save()
        return redirect(request.path)
    return render(request,'home.html',dict(c=c,choices=challenges,p=p,pts=pts,
        solves=c.progress_set.filter(solved__isnull=False).count(),
        hints=[(cost,body if i<p.opened else '') for i,(cost,body) in enumerate(c.hints)]))

def board(request):
    players=User.objects.filter(progress__solved__isnull=False).annotate(
        score=Sum('progress__score'),wins=Count('progress'),last=Max('progress__solved')
    ).order_by('-score','last','username')
    return render(request,'board.html',dict(players=players,board=True))
