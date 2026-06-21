from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Post


class BlogListView(ListView):
    model = Post
    template_name = "home.html"
    context_object_name = "posts"


class BlogDetailView(DetailView):
    model = Post
    template_name = "post_details.html"


class BlogCreateView(CreateView):
    model = Post
    template_name = "create_post.html"
    fields = ["title", "author", "body"]


class BlogUpdateView(UpdateView):
    model = Post
    template_name = "update_post.html"
    fields = ["title", "body"]


class BlogDeletePost(DeleteView):
    model = Post
    template_name = "delete_post.html"
    success_url = reverse_lazy("home")
