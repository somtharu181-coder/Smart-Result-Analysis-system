from .models import Recommendation
from .service.AI import generate_recommendation

def create_recommendation(student, subject, term, marks):
    ai_text = generate_recommendation(student, subject, marks)

    if ai_text:
        rec = Recommendation.objects.create(
            student=student,
            subject=subject,
            term=term,
            ai_message=ai_text,
            is_ai_generated=True
        )
    else:
        # fallback system (IMPORTANT)
        rec = Recommendation.objects.create(
            student=student,
            subject=subject,
            term=term,
            ai_message=None,
            default_message="Please concern your subject teacher",
            is_ai_generated=False
        )

    return rec