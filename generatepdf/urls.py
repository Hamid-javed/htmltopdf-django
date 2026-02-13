from django.urls import path

from . import views

urlpatterns = [
    path("", views.bill_form, name="bill_form"),
    path("extra/", views.extra_form, name="extra_form"),
]
