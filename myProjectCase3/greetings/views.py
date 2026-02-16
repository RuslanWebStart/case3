from django.shortcuts import render

from .forms import NameForm
from .models import Visitor


def home(request):
    greeting_name = None

    if request.method == "POST":
        form = NameForm(request.POST)
        if form.is_valid():
            visitor = form.save(commit=False)
            visitor.name = visitor.name.strip()
            visitor.save()
            greeting_name = visitor.name
            form = NameForm()  
        else:
            last_visitor = Visitor.objects.order_by("-id").first()
            if last_visitor:
                greeting_name = last_visitor.name
    else:
        form = NameForm()
        last_visitor = Visitor.objects.order_by("-id").first()
        if last_visitor:
            greeting_name = last_visitor.name

    return render(
        request,
        "greetings/index.html",
        {
            "form": form,
            "greeting_name": greeting_name,
        },
    )
