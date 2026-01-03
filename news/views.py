import requests
from django.shortcuts import render
from django.core.paginator import Paginator
from django.core.cache import cache

API_KEY = "2ebece56ce1d487086b20d127096cee9"

def news_view(request):
    query = request.GET.get('q', 'latest')
    country = request.GET.get('country', 'us')
    page_number = request.GET.get('page', 1)

    cache_key = f"news_{query}_{country}"
    articles = cache.get(cache_key)

    if not articles:
        url = (
            f"https://newsapi.org/v2/top-headlines?"
            f"q={query}&country={country}&apiKey={API_KEY}"
        )
        response = requests.get(url).json()
        articles = response.get('articles', [])
        cache.set(cache_key, articles, timeout=900)  # 15 minutes cache

    paginator = Paginator(articles, 5)
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
        'country': country,
    }
    return render(request, 'news/index.html', context)
