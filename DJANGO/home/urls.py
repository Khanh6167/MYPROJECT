from django.urls import path
from .views import home, post, signup, signin

urlpatterns = [
    path('', home.index_view, name='home'),
    path('404', home.four_view, name='404'),
    path('about', home.about_view, name='about'),
    path('base', home.base_view, name='base'),
    path('contact', home.contact_view, name='contact'),
    path('feature', home.feature_view, name='feature'),
    path('project', home.project_view, name='project'),
    path('service', home.service_view, name='service'),
    path('team', home.team_view, name='team'),
    path('testimonial', home.testimonial_view, name='testimonial'),
    path('post', post.post_list, name='post'),
    path('post/<int:post_id>/', post.post_detail, name='post_detail'),
    path('signup', signup.signup_view, name='signup'),
    path('signin', signin.signin_view, name='signin'),
    path('logout', home.logout_view, name='logout'),
]