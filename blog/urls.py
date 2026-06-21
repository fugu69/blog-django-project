from django.urls import path

from .views import (
    BlogListView,
    BlogDetailView,
    BlogCreateView,
    BlogUpdateView,
    BlogDeletePost,
)

urlpatterns = [
    path("", BlogListView.as_view(), name="home"),
    path("post/<int:pk>/", BlogDetailView.as_view(), name="post_details"),
    path("post/create/", BlogCreateView.as_view(), name="create_post"),
    path("post/<int:pk>/update/", BlogUpdateView.as_view(), name="update_post"),
    path("post/<int:pk>/delete/", BlogDeletePost.as_view(), name="delete_post"),
]
