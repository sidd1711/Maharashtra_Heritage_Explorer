from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from .models import HeritageArticle


def article_list_view(request):
    topic = request.GET.get('topic', '').strip()
    queryset = HeritageArticle.objects.filter(is_published=True)
    if topic:
        queryset = queryset.filter(topic=topic)

    paginator = Paginator(queryset, 6)
    page_obj = paginator.get_page(request.GET.get('page'))

    query_params = request.GET.copy()
    query_params.pop('page', None)

    return render(
        request,
        'heritage/list.html',
        {
            'page_obj': page_obj,
            'topics': HeritageArticle.TOPIC_CHOICES,
            'selected_topic': topic,
            'query_string': query_params.urlencode(),
        },
    )


def article_detail_view(request, slug):
    article = get_object_or_404(HeritageArticle, slug=slug, is_published=True)
    related_articles = (
        HeritageArticle.objects.filter(is_published=True, topic=article.topic)
        .exclude(pk=article.pk)[:3]
    )
    return render(
        request,
        'heritage/detail.html',
        {'article': article, 'related_articles': related_articles},
    )
