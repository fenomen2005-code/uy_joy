from django.urls import path
from . import views

urlpatterns = [
    path('majmualar/', views.majmualar, name='majmualar'),
    path('', views.bosh_sahifa, name='home'),
    path('uy/<uuid:public_id>/', views.uy_detail, name='uy_detail'),
    path('uy/<int:pk>/', views.uy_detail, name='legacy_detail'),
    path('sotuv/', views.bosh_sahifa, {'section': 'sotuv'}, name='sotuv'),
    path('ijara/', views.bosh_sahifa, {'section': 'ijara'}, name='ijara'),
    path('murojaat/', views.contact, name='contact'),
    path('royxatdan-otish/', views.register, name='register'),
    path('elon/yangi/', views.elon_qoshish, name='elon_qoshish'),
    path('elon/mening/', views.mening_elonlarim, name='mening_elonlarim'),
]