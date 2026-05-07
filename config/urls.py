"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include("user.urls")),
    path('project/', include("project.urls")),
    path('erko/', include("erko.urls")),
    path('aza/', include("aza.urls")),
    path('kolya/', include("kolya.urls")),
    path('adiljon/', include("adiljon.urls")),
    path('axmet/', include("axmet.urls")),
    path('dastan/', include("dastan.urls")),
    path('aydos/', include("aydos.urls")),
    path('nurlibek/', include("nurlibek.urls")),
    path('python/', include("python.urls")),
    path('test/', include("test.urls")),
    path('begzod/', include("begzod.urls")),
    path('anowka/', include("anowka.urls")),
    path('olim/', include("olim.urls")),
    path('vinicius/', include("vinicius.urls")),
    path('ronaldo/', include("ronaldo.urls")),
    path('neymar/', include("neymar.urls")),
    path('real/', include("real.urls")),
    path('islam/', include("islam.urls")),
    path('manzil/', include("manzil.urls")),
    path('sultan/', include("sultan.urls")),
    path('messi/', include("messi.urls")),
    path('ramos/', include("ramos.urls")),
    path('marcelo/', include("marcelo.urls")),
    path('magluwmatlar/', include("magluwmatlar.urls")),
    path('elektronika/', include("elektronika.urls")),
    path('mbappe/', include("mbappe.urls")),
    path('carreras/', include("carreras.urls")),
    path('everest/', include("everest.urls")),
    path('Annapurna/', include("Annapurna.urls")),
    path('Matterhorn/', include("Matterhorn.urls")),
    path('K2/', include("K2.urls")),
    path('NangaParbat/', include("NangaParbat.urls")),
    path('Eiger/', include("Eiger.urls")),
    path('Makalu/', include("Makalu.urls")),
    path('Lhotse/', include("Lhotse.urls")),
    path('Wycheproof/', include("Wycheproof.urls")),
    path('Manaslu/', include("Manaslu.urls")),
    path('Tinshokean/', include("Tinshokean.urls")),
    path('Mariana/', include("Mariana.urls")),
    path('Steam/', include("Steam.urls")),
    path('Hell/', include("Hell.urls")),
    path('Shilpiq/', include("Shilpiq.urls")),
    path('Royal/', include("Royal.urls")),
    path('Suur/', include("Suur.urls")),
    path('Bmw/', include("Bmw.urls")),
    path('Audi/', include("Audi.urls")),
    path('Lamborghini/', include("Lamborghini.urls")),





]