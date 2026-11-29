1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
import json
from pathlib import Path

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Q
from .models import Uy
from .forms import UyForm


@login_required
def bosh_sahifa(request, section=None):
    # Nashr qilingan e'lonlarni ko'rsatamiz
    uylar = Uy.objects.filter(tasdiqlangan=True)

    turi = section or request.GET.get('turi', '')
    tuman = request.GET.get('tuman', '')
    xonalar = request.GET.get('xonalar', '')
    narx_min = request.GET.get('narx_min', '')
    narx_max = request.GET.get('narx_max', '')

    if turi in ('sotuv', 'ijara'):
        uylar = uylar.filter(turi=turi)

    query = request.GET.get("q", "").strip()[:150]
    for word in query.split():
        districts = [key for key, label in Uy.TUMANLAR if word.casefold() in label.casefold()]
        uylar = uylar.filter(
            Q(sarlavha__icontains=word) | Q(manzil__icontains=word)
            | Q(tavsif__icontains=word) | Q(tuman__in=districts)
            | Q(turi__icontains=word)
        )

    if tuman:
        uylar = uylar.filter(tuman=tuman)

    if xonalar == '4':
        uylar = uylar.filter(xonalar_soni__gte=4)
    elif xonalar.isdigit():
        uylar = uylar.filter(xonalar_soni=int(xonalar))

    if narx_min.isdigit():
        uylar = uylar.filter(narx__gte=int(narx_min))

    if narx_max.isdigit():
        uylar = uylar.filter(narx__lte=int(narx_max))

    context = {
        'section': section,
        'uylar': uylar,
        'jami': uylar.count(),
        'tumanlar': Uy.TUMANLAR,
        'turi': turi,
        'tuman': tuman,
        'xonalar': xonalar,
        'narx_min': narx_min,
        'narx_max': narx_max,
    }
    return render(request, 'index.html', context)


@login_required
def uy_detail(request, public_id=None, pk=None):
    # Tasdiqlanmagan e'lonni faqat egasi ko'ra oladi, boshqalarga 404
    uy = get_object_or_404(Uy, **({"public_id": public_id} if public_id else {"pk": pk}))
    if not uy.tasdiqlangan and uy.egasi != request.user and not request.user.is_staff:
        from django.http import Http404
        raise Http404("E'lon topilmadi")
    if pk is not None:
        return redirect('uy_detail', public_id=uy.public_id)
    return render(request, 'uy_detail.html', {'uy': uy})


@login_required
def elon_qoshish(request):
    if request.method == 'POST':
        form = UyForm(request.POST, request.FILES)
        if form.is_valid():
            uy = form.save(commit=False)
            uy.egasi = request.user
            uy.tasdiqlangan = True
            uy.save()
            return redirect('home')
    else:
        form = UyForm()
    return render(request, 'elon_form.html', {'form': form})


@login_required
def mening_elonlarim(request):
    uylar = request.user.uylar.all()
    return render(request, 'mening_elonlarim.html', {'uylar': uylar})

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')
    return render(request, 'register.html', {'form': form})


@login_required
def contact(request):
    return render(request, 'contact.html')


@login_required
def majmualar(request):
    catalog = Path(__file__).with_name('data') / 'majmualar.json'
    projects = json.loads(catalog.read_text(encoding='utf-8'))
    return render(request, 'majmualar.html', {'projects': projects})
