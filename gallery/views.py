from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_GET, require_http_methods

from .data import GENRES, PAINTINGS
from .forms import GenreForm

GENRE_COOKIE = "gallery_genre"


@require_http_methods(["GET", "POST"])
def catalog(request):
    selected = request.COOKIES.get(GENRE_COOKIE, "all")
    if selected not in GENRES:
        selected = "all"

    form = GenreForm(initial={"genre": selected})
    if request.method == "POST":
        form = GenreForm(request.POST)
        if form.is_valid():
            # Cookie приходит вместе с перенаправлением. Следующий GET применяет жанр.
            response = redirect(reverse("gallery:catalog") + "#collection")
            response.set_cookie(
                GENRE_COOKIE,
                form.cleaned_data["genre"],
                max_age=30 * 24 * 60 * 60,
                httponly=True,
                samesite="Lax",
                secure=request.is_secure(),
            )
            return response

    paintings = [work for work in PAINTINGS if selected == "all" or work["genre"] == selected]
    return render(request, "gallery/catalog.html", {
        "form": form,
        "featured": PAINTINGS[0],
        "paintings": paintings,
        "selected_genre": GENRES[selected],
    }, status=400 if form.is_bound else 200)


@require_GET
def painting(request, slug):
    for work in PAINTINGS:
        if work["slug"] == slug:
            return render(request, "gallery/painting.html", {
                "work": work,
                "genre": GENRES[work["genre"]],
            })
    raise Http404("Картина не найдена")
