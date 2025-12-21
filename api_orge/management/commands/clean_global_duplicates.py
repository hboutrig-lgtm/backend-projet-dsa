from django.core.management.base import BaseCommand
from api_orge.models import GlobalEvaluation
from django.db.models import Count

class Command(BaseCommand):
    help = "🧹 حذف التقييمات الشاملة المكررة والاحتفاظ بأحدث نتيجة"

    def handle(self, *args, **kwargs):
        duplicates = (
            GlobalEvaluation.objects
            .values('eleveur', 'global_score', 'result')
            .annotate(count=Count('id'))
            .filter(count__gt=1)
        )

        if not duplicates:
            self.stdout.write(self.style.SUCCESS("✔ لا توجد تكرارات"))
            return

        total_deleted = 0

        for dup in duplicates:
            rows = GlobalEvaluation.objects.filter(
                eleveur=dup['eleveur'],
                global_score=dup['global_score'],
                result=dup['result']
            ).order_by('-date')

            # احتفظ بأحدث سجل فقط
            to_keep = rows.first()
            to_delete_qs = rows.exclude(id=to_keep.id)

            deleted_count = to_delete_qs.count()
            total_deleted += deleted_count

            # حذف آمن بدون Slice
            to_delete_qs.delete()

            self.stdout.write(
                self.style.WARNING(
                    f"🗑 حذف {deleted_count} من السجلات — الاحتفاظ بالسجل بتاريخ {to_keep.date}"
                )
            )

        self.stdout.write(self.style.SUCCESS(
            f"🎉 الانتهاء — مجموع المحذوف: {total_deleted}"
        ))
