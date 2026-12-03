
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.db.models import Avg
from django.utils import timezone

from .models import NewsPrediction
from .services import verify_news
from .forms import ImageUploadForm, URLForm
from .ocr import extract_text
from .url_detector import extract_article
from .ml_model import predict_news


def home(request):

    context = {
        "prediction": None,
        "confidence": None,
        "credibility_score": None,
        "credibility_level": None,
        "best_similarity": None,
        "best_article": None,
        "source_score": None,
        "reasons": [],
        "summary": None,
        "final_verdict": None,
        "evidence": None,
        "news": "",
    }

    if request.method == "POST":

        news = request.POST.get("news", "").strip()

        if news:

            context = verify_news(news)
            context["news"] = news

            NewsPrediction.objects.create(
                news=news,
                prediction=context["prediction"],
                confidence=context["confidence"],
            )

    return render(request, "index.html", context)


def history(request):

    predictions = NewsPrediction.objects.all().order_by("-created_at")

    return render(
        request,
        "history.html",
        {"predictions": predictions}
    )


def image_prediction(request):

    result = None
    confidence = None
    extracted_text = ""

    if request.method == "POST":

        form = ImageUploadForm(request.POST, request.FILES)

        if form.is_valid():

            image = form.cleaned_data["image"]

            storage = FileSystemStorage()
            filename = storage.save(image.name, image)
            image_path = storage.path(filename)

            extracted_text = extract_text(image_path)

            if extracted_text and extracted_text.strip():

                result, confidence = predict_news(extracted_text)
                confidence = round(confidence * 100, 2)

                NewsPrediction.objects.create(
                    news=extracted_text,
                    prediction=result,
                    confidence=confidence
                )

    else:
        form = ImageUploadForm()

    return render(
        request,
        "image_prediction.html",
        {
            "form": form,
            "prediction": result,
            "confidence": confidence,
            "text": extracted_text,
        },
    )


def url_prediction(request):

    result = None
    confidence = None
    article = ""
    article_title = ""
    error = None

    if request.method == "POST":

        form = URLForm(request.POST)

        if form.is_valid():

            url = form.cleaned_data["url"]

            # Extract article details
            article_data = extract_article(url)

            if article_data:

                # Extract actual article text from dictionary
                article = article_data.get("text", "")
                article_title = article_data.get("title", "")

                if article and article.strip():

                    # Send only text to RoBERTa
                    result, confidence = predict_news(article)

                    confidence = round(confidence * 100, 2)

                    # Save prediction in database
                    NewsPrediction.objects.create(
                        news=article,
                        prediction=result,
                        confidence=confidence
                    )

                else:
                    error = "Article text could not be extracted."

            else:
                error = "Unable to retrieve the article. Please try another URL."

    else:
        form = URLForm()

    return render(
        request,
        "url_prediction.html",
        {
            "form": form,
            "prediction": result,
            "confidence": confidence,
            "article": article,
            "article_title": article_title,
            "error": error,
        },
    )


def dashboard(request):

    total_predictions = NewsPrediction.objects.count()

    total_real = NewsPrediction.objects.filter(
        prediction="REAL"
    ).count()

    total_fake = NewsPrediction.objects.filter(
        prediction="FAKE"
    ).count()

    average_confidence = NewsPrediction.objects.aggregate(
        Avg("confidence")
    )["confidence__avg"]

    if average_confidence is None:
        average_confidence = 0

    today = timezone.now().date()

    today_predictions = NewsPrediction.objects.filter(
        created_at__date=today
    ).count()

    latest_predictions = NewsPrediction.objects.order_by(
        "-created_at"
    )[:10]

    return render(
        request,
        "dashboard.html",
        {
            "total_predictions": total_predictions,
            "total_real": total_real,
            "total_fake": total_fake,
            "average_confidence": round(average_confidence, 2),
            "today_predictions": today_predictions,
            "latest_predictions": latest_predictions,
        },
    )
