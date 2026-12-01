# Uncomment the imports before you add the code
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'djangoapp'
urlpatterns = [
    path("reviews/dealer/<int:dealer_id>", views.get_dealer_reviews),
    path("add_review", views.add_review),
    path("get_dealers", views.get_dealerships),
    path("get_dealers/<str:state>", views.get_dealerships),
    path("dealer/<int:dealer_id>", views.get_dealer_details),
    path("get_cars", views.get_cars, name="get_cars"),
    path("register", views.registration, name="register"),
    path("logout", views.logout_request, name="logout"),
    # # path for registration

    # path for login
    path(route="login", view=views.login_user, name='login'),

    # path for dealer reviews view

    # path for add a review view

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
