from django.shortcuts import render
from django.http import HttpResponse
from .forms import MahasiswaForm

def index(request):
    return HttpResponse("""
        <h1>Selamat Datang di Aplikasi Mahasiswa</h1>
        <p>Silakan akses <a href='/mahasiswa/input/'>halaman input mahasiswa</a></p>
    """)

def input_mahasiswa(request):
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            return render(request, 'mahasiswa/input.html', {'form': form})
    else:
        form = MahasiswaForm()
    return render(request, 'mahasiswa/input.html', {'form': form})
