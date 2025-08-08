from django.urls import pathform 
from .views import BooksListView, BooksDetailView, BooksCheckoutView, paymentComplete, SearchResultListView

urlpatterns = [
    path('', BooksListView.as_view(),name = 'list'),
    path('<int:pk>/', BooksDetailView.as_view(), name = 'detail'),
    path('<int:pk>/checkout/', BooksCheckoutView.as_view(), name = 'checkout'),
    path('complete/', paymentComplete, name = 'complete')
    path('search/', SearchResultListView.as_view(), name = 'search_results'),
]


