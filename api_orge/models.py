from django.db import models
# Create your models here.

class eleveur(models.Model):
    Nom_Prenom = models.CharField(max_length=100)

    DATE_NAISSANCE = models.DateField(null=True, blank=True, verbose_name="تاريخ الميلاد")
    gender = models.CharField(
        max_length=10,
        choices=[('ذكر', 'ذكر'), ('أنثى', 'أنثى')],
        default='ذكر',
        verbose_name="الجنس"
    )
    parent_name = models.CharField(max_length=100, verbose_name="اسم ولي الأمر", blank=True)
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف", blank=True)
    #Commune = models.CharField(max_length=100)
    # Document = models.ImageField(upload_to='uploads/docs')
   # daira_code = (
   #     ("Aïn Boucif", "Aïn Boucif",),
    #    ("Aziz", "Aziz"),
    #     ("Beni Slimane", "Beni Slimane"),
   #     ("Berrouaghia", "Berrouaghia"),
   #     ("Chahbounia", "Chahbounia"),
    #    ("Chellalet El Adhaoura", "Chellalet El Adhaoura"),
    #    ("El Azizia", "El Azizia"),
   #     ("El Guelb El Kebir", "El Guelb El Kebir"),
   #     ("El Omaria", "El Omaria"),
   #     ("Ksar Boukhari", "Ksar Boukhari"),
    #    ("Médéa", "Médéa"),
    #    ("Ouamri", "Ouamri"),
  #      ("Ouled Antar", "Ouled Antar"),
    #    ("Ouzera", "Ouzera"),
    #    ("Seghouane", "Seghouane"),
     #   ("Sidi Naâmane", "Sidi Naâmane"),
     #   ("Si Mahdjoub", "Si Mahdjoub"),
     #   ("Souagui", "Souagui"),
     #   ("Tablat", "Tablat"),

    #)
   # Daira = models.CharField(max_length=100, null=True, choices=daira_code, default="select...")


    def __str__(self):
        return self.Nom_Prenom

from django.db import models
from datetime import datetime
from .models import eleveur  # تأكد أن هذا هو نفس اسم كلاس الطفل

class VisionEvaluation(models.Model):
    eleveur = models.ForeignKey(
        eleveur,
        on_delete=models.CASCADE,
        related_name="vision_evaluations",
        verbose_name="الطفل"
    )

    date = models.DateTimeField(default=datetime.now, verbose_name="تاريخ التقييم")

    # مجموع النقاط حسب نوع الإجابة
    rare_total = models.IntegerField(default=0, verbose_name="مجموع نادراً")
    sometimes_total = models.IntegerField(default=0, verbose_name="مجموع أحياناً")
    often_total = models.IntegerField(default=0, verbose_name="مجموع كثيراً")

    # المجموع الكلي
    total_points = models.IntegerField(default=0, verbose_name="المجموع الكلي")

    # النتيجة النهائية (فرط / انخفاض / توازن)
    result = models.CharField(max_length=100, blank=True, null=True, verbose_name="النتيجة النهائية")

    def save(self, *args, **kwargs):
        """
        ⚙️ منطق التقييم داخل الجانب البصري
        """
        self.total_points = self.rare_total + self.sometimes_total + self.often_total

        if self.often_total > (self.rare_total + self.sometimes_total):
            self.result = "فرط في الحس البصري"
        elif self.rare_total > (self.sometimes_total + self.often_total):
            self.result = "انخفاض في الحس البصري"
        else:
            self.result = "توازن بصري"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"👁️ الجانب البصري لـ {self.eleveur.Nom_Prenom} ({self.date.strftime('%Y-%m-%d')})"

    class Meta:
        verbose_name = "تقييم الجانب البصري"
        verbose_name_plural = "تقييمات الجانب البصري"


class TactileEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="tactile_evaluations")
    date = models.DateTimeField(default=datetime.now)

    # مجموع النقاط حسب نوع الاستجابة
    rare_total = models.IntegerField(default=0)
    sometimes_total = models.IntegerField(default=0)
    often_total = models.IntegerField(default=0)

    # المجموع الكلي
    total_points = models.IntegerField(default=0)

    # النتيجة النهائية
    result = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        """
        ⚙️ منطق التقييم داخل الجانب اللمسي
        """
        self.total_points = self.rare_total + self.sometimes_total + self.often_total

        # تحديد النتيجة النهائية بناءً على توزيع النقاط
        if self.often_total > (self.rare_total + self.sometimes_total):
            self.result = "فرط في الحس اللمسي"
        elif self.rare_total > (self.sometimes_total + self.often_total):
            self.result = "انخفاض في الحس اللمسي"
        else:
            self.result = "توازن لمسي"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"🖐️ الجانب اللمسي لـ {self.eleveur.Nom_Prenom}"

    class Meta:
        verbose_name = "تقييم الجانب اللمسي"
        verbose_name_plural = "تقييمات الجانب اللمسي"




class MotorEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name='motor_evaluations')

    # ✅ مجموع التقديرات حسب نوع الإجابة
    rare_total = models.IntegerField(default=0)
    sometimes_total = models.IntegerField(default=0)
    often_total = models.IntegerField(default=0)

    # ✅ المجموعات الخاصة بالجانب نفسه (فرط / انخفاض)
    hyper_total = models.IntegerField(default=0)
    hypo_total = models.IntegerField(default=0)
    total_points = models.IntegerField(default=0)
    # ✅ النتيجة النهائية
    result = models.CharField(max_length=200)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"تقييم حركي - {self.eleveur.Nom_Prenom} ({self.date.strftime('%Y-%m-%d')})"



from datetime import datetime






from django.db import models
from datetime import datetime
from api_orge.models import eleveur  # ✅ تأكد من المسار الصحيح حسب مشروعك

class AuditoryEvaluation(models.Model):
    """
    👂 نموذج يمثل تقييم الجانب السمعي للطفل.
    يخزن النقاط الكلية لكل مستوى (نادراً / أحياناً / كثيراً)
    ويحسب النتيجة التفسيرية تلقائياً.
    """

    eleveur = models.ForeignKey(
        eleveur,
        on_delete=models.CASCADE,
        related_name="auditory_evaluations",
        verbose_name="الطفل"
    )

    date = models.DateTimeField(default=datetime.now, verbose_name="تاريخ التقييم")

    # 🟣 مجاميع التقدير
    rare_total = models.IntegerField(default=0, verbose_name="مجموع نادراً")
    sometimes_total = models.IntegerField(default=0, verbose_name="مجموع أحياناً")
    often_total = models.IntegerField(default=0, verbose_name="مجموع كثيراً")

    # 🧮 المجموع الكلي
    total_points = models.IntegerField(default=0, verbose_name="المجموع الكلي")

    # 🧩 النتيجة التفسيرية
    result = models.CharField(max_length=150, blank=True, null=True, verbose_name="النتيجة")

    def save(self, *args, **kwargs):
        """
        ⚙️ يتم هنا حساب المجموع النهائي وتوليد النتيجة التفسيرية
        قبل حفظ السجل في قاعدة البيانات.
        """
        # حساب المجموع الكلي
        self.total_points = self.rare_total + self.sometimes_total + self.often_total

        # تفسير النتيجة
        if self.often_total > (self.rare_total + self.sometimes_total):
            self.result = "🔺 فرط في الحس السمعي"
        elif self.rare_total > (self.sometimes_total + self.often_total):
            self.result = "🔻 انخفاض في الحس السمعي"
        else:
            self.result = "⚖️ توازن سمعي طبيعي"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"👂 تقييم سمعي - {self.eleveur.Nom_Prenom} ({self.date.strftime('%Y-%m-%d')})"

    class Meta:
        verbose_name = "تقييم الجانب السمعي"
        verbose_name_plural = "تقييمات الجانب السمعي"







class GustatoryEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="gustatory_evaluations")
    date = models.DateTimeField(default=datetime.now)

    # مجاميع التقدير
    rare_total = models.IntegerField(default=0)
    sometimes_total = models.IntegerField(default=0)
    often_total = models.IntegerField(default=0)

    # المجموع الكلي
    total_points = models.IntegerField(default=0)

    # النتيجة النهائية
    result = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        """
        ⚙️ منطق التقييم داخل الجانب التذوقي
        """
        self.total_points = self.rare_total + self.sometimes_total + self.often_total

        if self.often_total > (self.rare_total + self.sometimes_total):
            self.result = "فرط في الحس التذوقي"
        elif self.rare_total > (self.sometimes_total + self.often_total):
            self.result = "انخفاض في الحس التذوقي"
        else:
            self.result = "توازن تذوقي"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"👅 الجانب التذوقي لـ {self.eleveur.Nom_Prenom}"

    class Meta:
        verbose_name = "تقييم الجانب التذوقي"
        verbose_name_plural = "تقييمات الجانب التذوقي"






class ProprioceptiveEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="proprioceptive_evaluations")
    date = models.DateTimeField(default=datetime.now)

    rare_total = models.IntegerField(default=0)
    sometimes_total = models.IntegerField(default=0)
    often_total = models.IntegerField(default=0)
    total_points = models.IntegerField(default=0)

    result = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        """
        ⚙️ منطق التقييم داخل الجانب الحسّي العميق
        """
        self.total_points = self.rare_total + self.sometimes_total + self.often_total

        if self.often_total > (self.rare_total + self.sometimes_total):
            self.result = "فرط في الحس العميق"
        elif self.rare_total > (self.sometimes_total + self.often_total):
            self.result = "انخفاض في الحس العميق"
        else:
            self.result = "توازن في الحس العميق"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"🧠 الجانب الحسّي العميق لـ {self.eleveur.Nom_Prenom}"

    class Meta:
        verbose_name = "تقييم الجانب الحسّي العميق"
        verbose_name_plural = "تقييمات الجانب الحسّي العميق"




class OlfactoryEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="olfactory_evaluations")
    date = models.DateTimeField(default=datetime.now)

    rare_total = models.IntegerField(default=0)
    sometimes_total = models.IntegerField(default=0)
    often_total = models.IntegerField(default=0)
    total_points = models.IntegerField(default=0)

    result = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        """
        ⚙️ منطق التقييم داخل الجانب الشمّي
        """
        self.total_points = self.rare_total + self.sometimes_total + self.often_total

        if self.often_total > (self.rare_total + self.sometimes_total):
            self.result = "فرط في الحس الشمّي"
        elif self.rare_total > (self.sometimes_total + self.often_total):
            self.result = "انخفاض في الحس الشمّي"
        else:
            self.result = "توازن شمّي"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"👃 الجانب الشمّي لـ {self.eleveur.Nom_Prenom}"

    class Meta:
        verbose_name = "تقييم الجانب الشمّي"
        verbose_name_plural = "تقييمات الجانب الشمّي"



class GlobalEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="global_evaluations")
    date = models.DateTimeField(default=datetime.now)

    # الجوانب السبعة
    vision_total = models.IntegerField(default=0, verbose_name="الجانب البصري")
    auditory_total = models.IntegerField(default=0, verbose_name="الجانب السمعي")
    tactile_total = models.IntegerField(default=0, verbose_name="الجانب اللمسي")
    gustatory_total = models.IntegerField(default=0, verbose_name="الجانب التذوقي")
    olfactory_total = models.IntegerField(default=0, verbose_name="الجانب الشمي")
    motor_total = models.IntegerField(default=0, verbose_name="الجانب الحركي")
    proprioceptive_total = models.IntegerField(default=0, verbose_name="الجانب الحسّي العميق")

    # المجموع العام
    global_score = models.IntegerField(default=0, verbose_name="المجموع الكلي")

    # النتيجة النهائية حسب المسطرة
    result = models.CharField(max_length=100, blank=True, null=True, verbose_name="النتيجة النهائية")

    def save(self, *args, **kwargs):
        """
        ⚙️ حساب النتيجة الشاملة تلقائيًا
        """
        self.global_score = (
            self.vision_total
            + self.auditory_total
            + self.tactile_total
            + self.gustatory_total
            + self.olfactory_total
            + self.motor_total
            + self.proprioceptive_total
        )

        # 🧮 مقياس التقييم حسب النطاق:
        # من 70 إلى 109 → اضطراب بسيط
        # من 110 إلى 159 → اضطراب متوسط
        # من 160 إلى 210 → اضطراب شديد
        if self.global_score <= 109:
            self.result = "اضطراب بسيط"
        elif self.global_score <= 159:
            self.result = "اضطراب متوسط"
        else:
            self.result = "اضطراب شديد"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"🧩 تقييم شامل لـ {self.eleveur.Nom_Prenom} - {self.result}"

    class Meta:
        verbose_name = "تقييم شامل"
        verbose_name_plural = "التقييمات الشاملة"



''' المقياس السلوكي'''


from django.db import models
from datetime import datetime
from .models import eleveur  # إذا كان موديل الطفل في نفس الملف، تجاهل هذا السطر

class BehavioralEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="behavioral_evaluations")
    date = models.DateTimeField(default=datetime.now)

    # مجموعات الدرجات لكل محور
    repetitive_score = models.IntegerField(default=0)
    aggressive_score = models.IntegerField(default=0)
    impulsivity_score = models.IntegerField(default=0)
    attention_score = models.IntegerField(default=0)
    sleep_score = models.IntegerField(default=0)
    disorder_score = models.IntegerField(default=0)

    # المجموع الكلي والنتيجة العامة
    total_score = models.IntegerField(default=0)
    global_level = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"🧠 تقييم سلوكي لـ {self.eleveur.Nom_Prenom} بتاريخ {self.date.strftime('%Y-%m-%d')}"

    class Meta:
        verbose_name = "تقييم سلوكي"
        verbose_name_plural = "التقييمات السلوكية"

from django.db import models
from .models import eleveur  # تأكد أن هذا هو اسم الموديل الصحيح عندك

class PreLinguisticEvaluation(models.Model):
    eleveur = models.ForeignKey(eleveur, on_delete=models.CASCADE, related_name="prelinguistic_evaluations")
    date = models.DateTimeField(auto_now_add=True)
    total_score = models.IntegerField(default=0)
    global_level = models.CharField(max_length=100)

    auditory_score = models.IntegerField(default=0)
    visual_score = models.IntegerField(default=0)
    shared_attention_score = models.IntegerField(default=0)
    imitation_score = models.IntegerField(default=0)
    instruction_score = models.IntegerField(default=0)
    turn_taking_score = models.IntegerField(default=0)
    play_score = models.IntegerField(default=0)

    def __str__(self):
        return f"تقييم ما قبل اللغة - {self.eleveur.Nom_Prenom}"


class Activity(models.Model):
    SENSE_TYPES = [
        ("motor", "الجانب الحركي"),
        ("tactile", "الجانب اللمسي"),
        ("auditory", "الجانب السمعي"),
        ("vision", "الجانب البصري"),
        ("gustatory", "الجانب التذوقي"),
        ("olfactory", "الجانب الشمي"),
        ("proprioceptive", "الحس العميق"),
    ]

    LEVEL_TYPES = [
        ("hyper", "فرط حس"),
        ("hypo", "انخفاض حس"),
        ("normal", "متوازن"),
    ]

    sense = models.CharField(max_length=40, choices=SENSE_TYPES)
    level = models.CharField(max_length=20, choices=LEVEL_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} - {self.get_level_display()}"



