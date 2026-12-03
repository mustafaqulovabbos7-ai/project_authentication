from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    template_name = 'signup.html'
    success_url = reverse_lazy('myregisterapp:dashboard')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('myregisterapp:dashboard')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

def signin_view(request):
    if request.user.is_authenticated:
        return redirect('myregisterapp:dashboard')

    error_message = None

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('myregisterapp:dashboard')
            else:
                error_message = "Login yoki parol noto‘g‘ri."
        else:
            error_message = "Ma'lumotlarni to‘g‘ri kiriting."
    else:
        form = AuthenticationForm()

    return render(
        request,
        'signin.html',
        {'form': form, 'error_message': error_message},
    )


@login_required(login_url='myregisterapp:signin')
def dashboard_view(request):
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('myregisterapp:signin')