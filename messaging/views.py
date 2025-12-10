from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Message
from .forms import MessageForm
from django.contrib.auth.models import User

@login_required
def inbox(request):
    # All unique conversations
    messages = Message.objects.filter(recipient=request.user) | Message.objects.filter(sender=request.user)
    conversations = {}
    for msg in messages:
        other_user = msg.sender if msg.sender != request.user else msg.recipient
        if other_user not in conversations:
            conversations[other_user] = []
        conversations[other_user].append(msg)

    return render(request, 'messaging/inbox.html', {'conversations': conversations})

@login_required
def chat(request, user_id):
    other_user = get_object_or_404(User, id=user_id)
    messages = Message.objects.filter(
        sender__in=[request.user, other_user],
        recipient__in=[request.user, other_user]
    ).order_by('timestamp')

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.recipient = other_user
            msg.save()
            return redirect('chat', user_id=other_user.id)
    else:
        form = MessageForm()

    return render(request, 'messaging/chat.html', {'messages': messages, 'form': form, 'other_user': other_user})
