from django.db import models






class kirish(models.Model):
    sarlavha = models.CharField(max_length=100)
    matn = models.TextField()
    rasmim = models.ImageField(upload_to='images/')

class ishlar(models.Model):
    rasm = models.ImageField(upload_to='images/')
    nomi = models.CharField(max_length=100)
    matn = models.TextField()
    manzil = models.URLField()

class menHaqimda(models.Model):
    sarlavha = models.CharField(max_length=100)
    matn = models.TextField()
    ism = models.CharField(max_length=100)
    tugilgan_yilim = models.DateField()
    yashash_joyim = models.CharField(max_length=100)
    tilim = models.CharField(max_length=100)
    rasmim = models.ImageField(upload_to='images/')

class hizmatlar(models.Model):
    sarlavha = models.CharField(max_length=100)
    matn = models.TextField()

class bilimlar(models.Model):
    sarlavha = models.CharField(max_length=100)
    foiz = models.IntegerField()

class aloqa(models.Model):
    ikonka = models.ImageField(upload_to='images/')
    nomi = models.CharField(max_length=100)
    qiymati = models.CharField(max_length=100)

class contakt(models.Model):
    ism = models.CharField(max_length=100)
    email = models.EmailField()
    xabar = models.TextField()
    oqilgan = models.BooleanField(default=False)

    def __str__(self):
        return self.ism
    