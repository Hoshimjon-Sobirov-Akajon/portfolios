from django.shortcuts import render, redirect
from . import models
from . import a

def hope(request):
    kirish = models.kirish.objects.last()
    ishlar = models.ishlar.objects.all()
    menHaqimda = models.menHaqimda.objects.last()
    hizmatlar = models.hizmatlar.objects.all()
    bilimlar = models.bilimlar.objects.all()
    aloqa = models.aloqa.objects.all()
    context = {
        'kirish': kirish,
        'ishlar': ishlar,
        'menHaqimda': menHaqimda,
        'hizmatlar': hizmatlar,
        'bilimlar': bilimlar,
        'aloqa': aloqa,
    }

    if request.method == 'POST':
        ism = request.POST.get('ism')
        email = request.POST.get('email')
        xabar = request.POST.get('xabar')
        contakt = models.contakt.objects.create(
            ism = ism,
            email = email,
            xabar = xabar,
            oqilgan = False
        )

        matn = f"""👾Sizga portfoliodan yangi xabar bor👩‍💻;
                    yuboruvchi: {ism}
                    email: {email}
                    xabar: {xabar}"""
        a.send_telegram_message(text=matn)


        return redirect('hope')
    return render(request, 'index.html', context=context)
# Create your views here.
