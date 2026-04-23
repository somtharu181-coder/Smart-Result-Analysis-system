from django.test import TestCase
from custom_admin.models import Result_marks
from custom_admin.service.calculator import percentage 


# Create your tests here.
class PercentageTestCase(TestCase):

    def test_percentage_calculation(self):
        result = Result_marks.objects.create(
            math=80,
            science=70,
            english=75,
            nepali=85,
            social=90,
            health=88,
            badigadmala=82,
            full_marks=100
        )

        subject_percentage, overall_percentage = percentage(result)

        self.assertEqual(subject_percentage["Math"], 80.0)
        self.assertEqual(subject_percentage['Science'], 70.0)
        self.assertEqual(subject_percentage["English"], 75.0)
        self.assertEqual(subject_percentage["Nepali"], 85.0)
        self.assertEqual(subject_percentage["Social"], 90.0)
        self.assertEqual(subject_percentage["Health"], 88.0)
        self.assertEqual(subject_percentage["Badigadmala"], 82.0)

        self.assertAlmostEqual(overall_percentage, 81.43, places=2)
