from rest_framework import serializers
from api_orge.models import eleveur as EleveurModel, VisionEvaluation,MotorEvaluation,AuditoryEvaluation,GustatoryEvaluation,ProprioceptiveEvaluation,OlfactoryEvaluation,TactileEvaluation,PreLinguisticEvaluation  # ✅ لاحظ التسمية المختلفة هنا



# 🔹 Serializer خاص بالموديل eleveur
class EleveurSerializer(serializers.ModelSerializer):
    class Meta:
        model = EleveurModel
        fields = '__all__'
'''''''''
# 🔹 Serializer خاص بالتقييم الحسي
class SensoryEvaluationSerializer(serializers.ModelSerializer):
    eleveur = EleveurSerializer(read_only=True)

    eleveur_id = serializers.PrimaryKeyRelatedField(
        queryset=EleveurModel.objects.all(),  # ✅ نستعمل اسم الموديل الحقيقي الآن
        source='eleveur',
        write_only=True
    )

    class Meta:
        model = SensoryEvaluation
        fields = '__all__'
        read_only_fields = ['id', 'date']

'''
from rest_framework import serializers
from api_orge.models import eleveur as EleveurModel
from .models import VisionEvaluation

class VisionEvaluationSerializer(serializers.ModelSerializer):
    # نعرض اسم الطفل فقط للقراءة
    eleveur = serializers.StringRelatedField(read_only=True)

    # نستخدم eleveur_id للحفظ (ربط الطفل بالتقييم)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        source='eleveur',
        queryset=EleveurModel.objects.all(),
        write_only=True
    )

    class Meta:
        model = VisionEvaluation
        fields = '__all__'



from .models import eleveur, MotorEvaluation

class MotorEvaluationSerializer(serializers.ModelSerializer):
    eleveur_id = serializers.PrimaryKeyRelatedField(
        source='eleveur',
        queryset=eleveur.objects.all(),
        write_only=True
    )
    eleveur_name = serializers.CharField(source='eleveur.Nom_Prenom', read_only=True)

    class Meta:
        model = MotorEvaluation
        fields = [
            'id',
            'eleveur_id',
            'eleveur_name',
            'date',
            'rare_total',
            'sometimes_total',
            'often_total',
            'hyper_total',
            'hypo_total',
            'total_points',
            'result'
        ]


class GustatoryEvaluationSerializer(serializers.ModelSerializer):
    eleveur = serializers.StringRelatedField(read_only=True)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        queryset=EleveurModel.objects.all(),
        source='eleveur',
        write_only=True
    )

    class Meta:
        model = GustatoryEvaluation
        fields = '__all__'











from rest_framework import serializers
from .models import AuditoryEvaluation
from api_orge.models import eleveur as EleveurModel


class AuditoryEvaluationSerializer(serializers.ModelSerializer):
    eleveur = serializers.StringRelatedField(read_only=True)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        source='eleveur',
        queryset=EleveurModel.objects.all(),
        write_only=True
    )

    class Meta:
        model = AuditoryEvaluation
        fields = [
            'id', 'eleveur', 'eleveur_id',
            'rare_total', 'sometimes_total', 'often_total',
            'total_points', 'result', 'date'
        ]



class ProprioceptiveEvaluationSerializer(serializers.ModelSerializer):
    eleveur = serializers.StringRelatedField(read_only=True)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        queryset=EleveurModel.objects.all(),
        source='eleveur',
        write_only=True
    )

    class Meta:
        model = ProprioceptiveEvaluation
        fields = '__all__'



class OlfactoryEvaluationSerializer(serializers.ModelSerializer):
    eleveur = serializers.StringRelatedField(read_only=True)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        queryset=EleveurModel.objects.all(),
        source='eleveur',
        write_only=True
    )
    class Meta:
        model = OlfactoryEvaluation
        fields = '__all__'


from rest_framework import serializers
from .models import eleveur, TactileEvaluation

class TactileEvaluationSerializer(serializers.ModelSerializer):
    eleveur = serializers.StringRelatedField(read_only=True)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        source='eleveur',
        queryset=EleveurModel.objects.all(),
        write_only=True
    )

    class Meta:
        model = TactileEvaluation
        fields = [
            'id', 'eleveur', 'eleveur_id',
            'rare_total', 'sometimes_total', 'often_total',
            'total_points', 'result', 'date'
        ]

from rest_framework import serializers
from .models import GlobalEvaluation

class GlobalEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = GlobalEvaluation
        fields = [
            "id",
            "date",
            "vision_total",
            "auditory_total",
            "tactile_total",
            "gustatory_total",
            "olfactory_total",
            "motor_total",
            "proprioceptive_total",
            "global_score",
            "result"
        ]






from rest_framework import serializers
from .models import BehavioralEvaluation



from rest_framework import serializers
from .models import BehavioralEvaluation, eleveur


class BehavioralEvaluationSerializer(serializers.ModelSerializer):
    eleveur_name = serializers.CharField(source='eleveur.Nom_Prenom', read_only=True)
    eleveur_id = serializers.PrimaryKeyRelatedField(
        source='eleveur',  # الربط مع الموديل
        queryset=eleveur.objects.all(),  # ✅ مهم جداً
        write_only=True
    )
    date = serializers.DateTimeField(format="%d/%m/%Y %H:%M:%S", read_only=True)

    class Meta:
        model = BehavioralEvaluation
        fields = [
            'id',
            'eleveur_id',   # يُرسل من React
            'eleveur_name', # للعرض فقط
            'date',
            'repetitive_score',
            'aggressive_score',
            'impulsivity_score',
            'attention_score',
            'sleep_score',
            'disorder_score',
            'total_score',
            'global_level',
        ]



class PreLinguisticEvaluationSerializer(serializers.ModelSerializer):
    # ⚙️ eleveur_id من React لكن ليس مطلوب للحفظ داخل قاعدة البيانات
    eleveur_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    eleveur_name = serializers.CharField(source='eleveur.Nom_Prenom', read_only=True)

    class Meta:
        model = PreLinguisticEvaluation
        fields = [
            'id',
            'eleveur',
            'eleveur_id',
            'eleveur_name',
            'total_score',
            'global_level',
            'auditory_score',
            'visual_score',
            'shared_attention_score',
            'imitation_score',
            'instruction_score',
            'turn_taking_score',
            'play_score',
            'date',
        ]
        read_only_fields = ['eleveur', 'eleveur_name', 'date']



from rest_framework import serializers
from .models import Activity

class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = [
            "id",
            "sense",
            "level",
            "title",
            "description",
            "image_url",
            "video_url",
        ]
