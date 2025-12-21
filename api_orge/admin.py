from django.contrib import admin
from .models import eleveur,VisionEvaluation,MotorEvaluation,AuditoryEvaluation,GustatoryEvaluation,ProprioceptiveEvaluation,OlfactoryEvaluation,TactileEvaluation,GlobalEvaluation,BehavioralEvaluation,PreLinguisticEvaluation

# Register your models here.
admin.site.register(eleveur)
admin.site.register(VisionEvaluation)
admin.site.register(MotorEvaluation)
admin.site.register(AuditoryEvaluation)
admin.site.register(GustatoryEvaluation)
admin.site.register(ProprioceptiveEvaluation)
admin.site.register(OlfactoryEvaluation)
admin.site.register(TactileEvaluation)
admin.site.register(GlobalEvaluation)
admin.site.register(BehavioralEvaluation)
admin.site.register(PreLinguisticEvaluation)
#@admin.register(eleveur)
#class eleveurAdmin(admin.ModelAdmin):
    #list_display = ['Nom_Prenom', 'DATE_NAISSANCE', 'gender', 'parent_name', 'phone']

#@admin.register(SensoryEvaluation)
#class SensoryAdmin(admin.ModelAdmin):
   # list_display = ['eleveur', 'date']
    #list_filter = ['date']