from django.contrib.auth.models import User
from django.db import models
from django.core.exceptions import ValidationError

#  creatiing table for the system user 
class SystemUser(models.Model):
    ROLE = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE)
    full_name = models.CharField(max_length=150)
    created_time = models.DateTimeField(auto_now_add=True)

# creating table for storing the school class
class SchoolClass(models.Model):
        name = models.CharField(max_length=50)
        
        def __str__(self):
            return self.name
        
# creating table for storing student information
class Student(models.Model):
    user = models.OneToOneField(SystemUser, on_delete=models.CASCADE, null=True, blank=True)

    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    roll_no = models.PositiveIntegerField(unique=True)

    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE)

    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    parent_contact = models.CharField(max_length=15)
    address = models.TextField()
    gender = models.CharField(
        max_length=10,
        choices=[('male', 'Male'), ('female', 'Female')],
        null=True,
        blank=True
    )

    admission_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

# creating tale for storing subjects
class Subject(models.Model):
    name = models.CharField(max_length=100)
    full_mark = models.PositiveIntegerField(default=100)

    classes = models.ManyToManyField(SchoolClass, related_name="subjects")

    is_optional = models.BooleanField(default=False)

    def __str__(self):
        return self.name

# creating table for storing student particular subject
class StudentSubject(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("student", "subject")

# creating table that store term detail
class Term(models.Model):
    number = models.PositiveIntegerField()
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
# creating table that store marks of the student in a particular subject
class ResultMarks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)

    marks_obtained = models.FloatField(default=0)

    class Meta:
        unique_together = ("student", "subject", "term")
    
    def clean(self):
        if self.marks_obtained < 0:
            raise ValidationError("Marks cannot be negative")

# creating table that store the calculated result of the each student
class CalculatedResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE)

    percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    gpa = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    class Meta:
        unique_together = ("student", "term", "school_class")

# creating table that store the report pdf of each student
class ReportPdf(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)

    file = models.FileField(upload_to="reports/%Y/%m/")

    class Meta:
        unique_together = ("student", "term")



# creating table for storing the attandance of the student 
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)

    total_days = models.PositiveIntegerField()
    present_days = models.PositiveIntegerField()

    class Meta:
        unique_together = ("student", "term")
    
    def clean(self):
        if self.present_days > self.total_days:
            raise ValidationError("Present days cannot be greater than total days")
        

# creating table that store the messege/recomendation of each studen according to there marks obtain 
class Recommendation(models.Model):
    student = models.ForeignKey("Student", on_delete=models.CASCADE)
    term = models.ForeignKey("Term", on_delete=models.CASCADE)
    subject = models.ForeignKey("Subject", on_delete=models.CASCADE)

    # AI generated message (main output)
    ai_message = models.TextField(null=True, blank=True)

    # fallback message (always safe)
    default_message = models.TextField(
        default="Please concern your subject teacher"
    )

    # system tracking
    is_ai_generated = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "term", "subject")