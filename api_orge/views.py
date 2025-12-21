from django.shortcuts import render
from api_orge.models import eleveur
from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from .models import VisionEvaluation ,AuditoryEvaluation,MotorEvaluation,TactileEvaluation,OlfactoryEvaluation,GustatoryEvaluation,ProprioceptiveEvaluation,GlobalEvaluation,Activity
from .serializers import EleveurSerializer, VisionEvaluationSerializer, AuditoryEvaluationSerializer,TactileEvaluationSerializer,MotorEvaluationSerializer,OlfactoryEvaluationSerializer,ProprioceptiveEvaluationSerializer,GlobalEvaluationSerializer,BehavioralEvaluationSerializer
from rest_framework import viewsets, status
from .serializers import ActivitySerializer


# Create your views here.


class eleveurView(viewsets.ModelViewSet):
   # permission_classes = (IsAuthenticated, ) #Generated token f77fa6948b0b92d77d565c8ab3d1c7093355378a for user hamid
    queryset = eleveur.objects.all().order_by('-id')
    serializer_class = EleveurSerializer


class TactileEvaluationView(viewsets.ModelViewSet):
    queryset = TactileEvaluation.objects.all().order_by('-date')
    serializer_class = TactileEvaluationSerializer



@api_view(['DELETE'])
def delete_child(request, eleveur_id):
    try:
        child = eleveur.objects.get(id=eleveur_id)
        child.delete()
        return Response({"message": "تم حذف الطفل بنجاح"}, status=200)
    except eleveur.DoesNotExist:
        return Response({"error": "الطفل غير موجود"}, status=404)



















class VisionEvaluationView(viewsets.ModelViewSet):
    queryset = VisionEvaluation.objects.all().order_by('-date')
    serializer_class = VisionEvaluationSerializer

@api_view(['POST'])
def save_vision_evaluation(request):
    serializer = VisionEvaluationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "✅ تم حفظ تقييم الجانب البصري بنجاح!"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




# ✅ ViewSet لإدارة CRUD عبر لوحة التحكم
class MotorEvaluationView(viewsets.ModelViewSet):
    queryset = MotorEvaluation.objects.all().order_by('-date')
    serializer_class = MotorEvaluationSerializer


# ✅ لحفظ تقييم جديد من React
@api_view(['POST'])
def save_motor_evaluation(request):
    serializer = MotorEvaluationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()  # سيحفظ eleveur تلقائياً
        return Response({
            "message": "تم حفظ التقييم الحركي بنجاح!",
            "data": serializer.data
        }, status=201)

    return Response(serializer.errors, status=400)


@api_view(['GET'])
def get_motor_evaluations(request, eleveur_id):
    evaluations = MotorEvaluation.objects.filter(eleveur_id=eleveur_id).order_by("-date")
    serializer = MotorEvaluationSerializer(evaluations, many=True)
    return Response(serializer.data)


# ✅ لجلب جميع تقييمات الحركة
@api_view(['GET'])
def list_motor_evaluations(request):
    evaluations = MotorEvaluation.objects.all().order_by('-date')
    serializer = MotorEvaluationSerializer(evaluations, many=True)
    return Response(serializer.data)




from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import AuditoryEvaluation
from .serializers import AuditoryEvaluationSerializer

# 🔹 ViewSet لعرض التقييمات أو إدارتها إن أردت
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import AuditoryEvaluation, eleveur
from .serializers import AuditoryEvaluationSerializer


# 🔹 ViewSet افتراضي لعرض / تعديل التقييمات من Django Admin أو Postman
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import AuditoryEvaluation
from .serializers import AuditoryEvaluationSerializer
from api_orge.models import eleveur as EleveurModel


# ✅ عرض كل التقييمات (اختياري)
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import AuditoryEvaluation
from .serializers import AuditoryEvaluationSerializer
from api_orge.models import eleveur as EleveurModel


class AuditoryEvaluationView(viewsets.ModelViewSet):
    queryset = AuditoryEvaluation.objects.all().order_by('-date')
    serializer_class = AuditoryEvaluationSerializer


@api_view(['POST'])
def save_auditory(request):
    try:
        print("📥 البيانات المستلمة:", request.data)

        eleveur_id = request.data.get('eleveur_id')
        if not eleveur_id:
            return Response({"error": "❌ لم يتم إرسال معرف الطفل (eleveur_id)."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            child = EleveurModel.objects.get(id=eleveur_id)
        except EleveurModel.DoesNotExist:
            return Response({"error": "❌ الطفل غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        rare = int(request.data.get('rare_total', 0))
        sometimes = int(request.data.get('sometimes_total', 0))
        often = int(request.data.get('often_total', 0))

        evaluation = AuditoryEvaluation.objects.create(
            eleveur=child,
            rare_total=rare,
            sometimes_total=sometimes,
            often_total=often,
        )

        serializer = AuditoryEvaluationSerializer(evaluation)

        return Response({
            "message": f"✅ تم حفظ تقييم الجانب السمعي بنجاح للطفل: {child.Nom_Prenom}",
            "evaluation": serializer.data
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        print("💥 خطأ أثناء الحفظ:", str(e))
        return Response({"error": f"⚠️ خطأ أثناء الحفظ: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import GustatoryEvaluation

class OlfactoryEvaluationView(viewsets.ModelViewSet):
    queryset = OlfactoryEvaluation.objects.all().order_by('-date')
    serializer_class = OlfactoryEvaluationSerializer
# 🧒 عرض الأطفال
@api_view(['GET'])
def get_eleveurs(request):
    eleveurs = Eleveur.objects.all().values('id', 'Nom_Prenom')
    return Response(list(eleveurs))


from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import GustatoryEvaluation, eleveur
from .serializers import GustatoryEvaluationSerializer


# 🔹 عرض جميع التقييمات + CRUD (للاطلاع من لوحة الإدارة أو Postman)
class GustatoryEvaluationView(viewsets.ModelViewSet):
    queryset = GustatoryEvaluation.objects.all().order_by('-date')
    serializer_class = GustatoryEvaluationSerializer


# 🔸 حفظ تقييم جديد قادم من React
@api_view(['POST'])
def save_gustatory(request):
    """
    🧠 دالة مخصصة لحفظ تقييم الجانب التذوقي (حاسة التذوق)
    """
    try:
        # 🔹 جلب الطفل (eleveur) من قاعدة البيانات
        eleveur_obj = eleveur.objects.get(id=request.data.get('eleveur_id'))

        # 🔹 إنشاء تقييم جديد
        evaluation = GustatoryEvaluation.objects.create(
            eleveur=eleveur_obj,
            rare_total=request.data.get('rare_total', 0),
            sometimes_total=request.data.get('sometimes_total', 0),
            often_total=request.data.get('often_total', 0)
        )

        # يتم حساب total_points و result تلقائيًا داخل save() في الموديل ✅
        evaluation.save()

        # 🔹 نُعيد الرد إلى React
        return Response({
            "message": "✅ تم حفظ تقييم الجانب التذوقي بنجاح!",
            "eleveur": eleveur_obj.Nom_Prenom,
            "rare_total": evaluation.rare_total,
            "sometimes_total": evaluation.sometimes_total,
            "often_total": evaluation.often_total,
            "total_points": evaluation.total_points,
            "result": evaluation.result,
        }, status=status.HTTP_201_CREATED)

    except eleveur.DoesNotExist:
        return Response(
            {"error": "❌ الطفل المحدد غير موجود."},
            status=status.HTTP_404_NOT_FOUND
        )

    except Exception as e:
        return Response(
            {"error": f"⚠️ حدث خطأ أثناء الحفظ: {str(e)}"},
            status=status.HTTP_400_BAD_REQUEST
        )





from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import ProprioceptiveEvaluation

class ProprioceptiveEvaluationView(viewsets.ModelViewSet):
    queryset = ProprioceptiveEvaluation.objects.all().order_by('-date')
    serializer_class = ProprioceptiveEvaluationSerializer
# 🧠 حفظ تقييم الجانب الحس العميق
# 🧠 حفظ تقييم الجانب الحس العميق
@api_view(['POST'])
def save_proprioceptive(request):
    try:
        eleveur_obj = eleveur.objects.get(id=request.data.get('eleveur_id'))
        evaluation = ProprioceptiveEvaluation.objects.create(
            eleveur=eleveur_obj,
            rare_total=request.data.get('rare_total', 0),
            sometimes_total=request.data.get('sometimes_total', 0),
            often_total=request.data.get('often_total', 0),
            total_points=request.data.get('total_points', 0)
        )

        return Response({
            "message": "✅ تم حفظ تقييم الجانب الحسّي العميق بنجاح!",
            "result": evaluation.result,
            "eleveur": eleveur_obj.Nom_Prenom,
            "total_points": evaluation.total_points,
        }, status=status.HTTP_201_CREATED)

    except EleveurModel.DoesNotExist:
        return Response({"error": "❌ الطفل غير موجود."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": f"⚠️ خطأ أثناء الحفظ: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)





from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import OlfactoryEvaluation
from .serializers import OlfactoryEvaluationSerializer


@api_view(['POST'])
def save_olfactory(request):
    serializer = OlfactoryEvaluationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "✅ تم حفظ تقييم الجانب الشمّي بنجاح!",
            "result": serializer.data.get("result")
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_olfactory_evaluations(request):
    evaluations = OlfactoryEvaluation.objects.all().order_by('-date')
    serializer = OlfactoryEvaluationSerializer(evaluations, many=True)
    return Response(serializer.data)





from rest_framework import viewsets
from .models import GlobalEvaluation
from .serializers import GlobalEvaluationSerializer

class GlobalEvaluationView(viewsets.ModelViewSet):
    queryset = GlobalEvaluation.objects.all().order_by('-date')
    serializer_class = GlobalEvaluationSerializer




# 🔹 ViewSet لعرض جميع التقييمات الشاملة
@api_view(['POST'])
def calculate_global_evaluation(request):
    """
    🔹 حساب التقييم الشامل للطفل بناءً على آخر تقييم من كل جانب
    """

    eleveur_id = request.data.get("eleveur_id")

    if not eleveur_id:
        return Response({"error": "❗ يجب إرسال معرف الطفل (eleveur_id)"}, status=400)

    try:
        child = eleveur.objects.get(id=eleveur_id)
    except eleveur.DoesNotExist:
        return Response({"error": "❗ الطفل غير موجود"}, status=404)

    # 🟦 آخر تقييم من كل جانب
    vision = VisionEvaluation.objects.filter(eleveur=child).last()
    auditory = AuditoryEvaluation.objects.filter(eleveur=child).last()
    tactile = TactileEvaluation.objects.filter(eleveur=child).last()
    gustatory = GustatoryEvaluation.objects.filter(eleveur=child).last()
    olfactory = OlfactoryEvaluation.objects.filter(eleveur=child).last()
    motor = MotorEvaluation.objects.filter(eleveur=child).last()
    proprioceptive = ProprioceptiveEvaluation.objects.filter(eleveur=child).last()

    # 🟨 جمع النقاط
    rare_total = sum([getattr(x, "rare_total", 0) for x in
                      [vision, auditory, tactile, gustatory, olfactory, motor, proprioceptive]])

    sometimes_total = sum([getattr(x, "sometimes_total", 0) for x in
                           [vision, auditory, tactile, gustatory, olfactory, motor, proprioceptive]])

    often_total = sum([getattr(x, "often_total", 0) for x in
                       [vision, auditory, tactile, gustatory, olfactory, motor, proprioceptive]])

    total_points = rare_total + sometimes_total + often_total

    # 🧠 تحديد النتيجة
    if total_points <= 109:
        global_result = "اضطراب بسيط"
    elif total_points <= 159:
        global_result = "اضطراب متوسط"
    else:
        global_result = "اضطراب شديد"

    # 🛑 قبل إنشاء تقييم جديد → تحقق إن كان نفس التقييم موجود
    exists = GlobalEvaluation.objects.filter(
        eleveur=child,
        global_score=total_points,
        result=global_result,
        vision_total=getattr(vision, "total_points", 0),
        auditory_total=getattr(auditory, "total_points", 0),
        tactile_total=getattr(tactile, "total_points", 0),
        gustatory_total=getattr(gustatory, "total_points", 0),
        olfactory_total=getattr(olfactory, "total_points", 0),
        motor_total=getattr(motor, "total_points", 0),
        proprioceptive_total=getattr(proprioceptive, "total_points", 0),
    ).first()

    if exists:
        # إعادة نفس السجل بدل التكرار
        return Response({
            "child": child.Nom_Prenom,
            "date": exists.date,
            "total_points": exists.global_score,
            "global_result": exists.result,
            "message": "⚠️ نفس التقييم موجود مسبقاً (تم منع التكرار)"
        }, status=200)

    # 🟩 إنشاء تقييم جديد لأنه ليس مكرراً
    new_eval = GlobalEvaluation.objects.create(
        eleveur=child,
        vision_total=getattr(vision, "total_points", 0),
        auditory_total=getattr(auditory, "total_points", 0),
        tactile_total=getattr(tactile, "total_points", 0),
        gustatory_total=getattr(gustatory, "total_points", 0),
        olfactory_total=getattr(olfactory, "total_points", 0),
        motor_total=getattr(motor, "total_points", 0),
        proprioceptive_total=getattr(proprioceptive, "total_points", 0),
        global_score=total_points,
        result=global_result
    )

    return Response({
        "child": child.Nom_Prenom,
        "date": new_eval.date,
        "total_points": total_points,
        "global_result": global_result,
        "message": "✅ تم إنشاء تقييم جديد"
    }, status=201)



@api_view(['POST'])
def child_evaluation_summary(request):
    """
    📊 يعيد جدول يحتوي على آخر تقييمات كل الجوانب لطفل محدد
    """
    eleveur_id = request.data.get("eleveur_id")
    if not eleveur_id:
        return Response({"error": "يجب تحديد معرف الطفل"}, status=400)

    try:
        child = eleveur.objects.get(id=eleveur_id)
    except eleveur.DoesNotExist:
        return Response({"error": "الطفل غير موجود"}, status=404)

    # ⚙️ دالة مساعدة لجلب آخر تقييم حسب التاريخ
    def get_last(model):
        obj = model.objects.filter(eleveur=child).order_by("-date").first()

        if not obj:
            return {
                "rare_total": 0,
                "sometimes_total": 0,
                "often_total": 0,
                "total": 0,
            }

        return {
            "rare_total": getattr(obj, "rare_total", 0),
            "sometimes_total": getattr(obj, "sometimes_total", 0),
            "often_total": getattr(obj, "often_total", 0),
            "total": getattr(obj, "total_points", 0),
        }

    # 📌 جميع الجوانب
    data = {
        "vision": get_last(VisionEvaluation),
        "auditory": get_last(AuditoryEvaluation),
        "tactile": get_last(TactileEvaluation),
        "gustatory": get_last(GustatoryEvaluation),
        "olfactory": get_last(OlfactoryEvaluation),
        "motor": get_last(MotorEvaluation),
        "proprioceptive": get_last(ProprioceptiveEvaluation),
    }

    # 🧮 المجموع الكلي
    totals = {
        "rare_total": sum(v["rare_total"] for v in data.values()),
        "sometimes_total": sum(v["sometimes_total"] for v in data.values()),
        "often_total": sum(v["often_total"] for v in data.values()),
        "total_points": sum(v["total"] for v in data.values()),
    }

    return Response({
        "child": child.Nom_Prenom,
        "evaluations": data,
        "totals": totals,
    })

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import BehavioralEvaluation, eleveur
from .serializers import BehavioralEvaluationSerializer




class BehavioralEvaluationView(viewsets.ModelViewSet):
    """عرض كل التقييمات السلوكية"""
    queryset = BehavioralEvaluation.objects.all().order_by('-date')
    serializer_class = BehavioralEvaluationSerializer


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import eleveur, BehavioralEvaluation
from .serializers import BehavioralEvaluationSerializer

@api_view(['POST'])
def save_behavioral_evaluation(request):
    print("📩 البيانات المستقبلة:", request.data)

    serializer = BehavioralEvaluationSerializer(data=request.data)

    if serializer.is_valid():
        evaluation = serializer.save()
        print("✅ تم الحفظ:", evaluation)
        return Response({
            "message": "تم حفظ التقييم السلوكي بنجاح",
            "total": evaluation.total_score,
            "level": evaluation.global_level
        }, status=201)

    print("❌ أخطاء:", serializer.errors)  # 👈 هنا نرى الخطأ الحقيقي
    return Response(serializer.errors, status=400)


@api_view(['GET'])
def get_behavioral_evaluations(request, eleveur_id):
    """📊 عرض كل التقييمات السلوكية لطفل معين"""
    from .models import BehavioralEvaluation
    from .serializers import BehavioralEvaluationSerializer

    try:
        evaluations = BehavioralEvaluation.objects.filter(eleveur__id=eleveur_id).order_by('-date')
    except Exception:
        return Response({"error": "❌ لم يتم العثور على تقييمات لهذا الطفل."}, status=status.HTTP_404_NOT_FOUND)

    serializer = BehavioralEvaluationSerializer(evaluations, many=True)
    return Response(serializer.data)




from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import eleveur, PreLinguisticEvaluation
from .serializers import PreLinguisticEvaluationSerializer

@api_view(['POST'])
def save_prelinguistic_evaluation(request):
    """🧠 حفظ تقييم مهارات ما قبل اللغة مع حساب صحيح للمجموع"""

    data = request.data
    print("🧾 البيانات المستقبلة:", data)

    # 1️⃣ التحقق من الطفل
    eleveur_id = data.get("eleveur_id")
    if not eleveur_id:
        return Response({"error": "❌ لم يتم تحديد الطفل"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        child = eleveur.objects.get(id=int(eleveur_id))
    except eleveur.DoesNotExist:
        return Response({"error": "❌ الطفل غير موجود"}, status=status.HTTP_404_NOT_FOUND)

    # 2️⃣ استخراج درجات المحاور
    auditory = int(data.get("auditory_score", 0))
    visual = int(data.get("visual_score", 0))
    shared_attention = int(data.get("shared_attention_score", 0))
    imitation = int(data.get("imitation_score", 0))
    instruction = int(data.get("instruction_score", 0))
    turn_taking = int(data.get("turn_taking_score", 0))
    play = int(data.get("play_score", 0))

    # 3️⃣ حساب المجموع الكلي داخل Django — وليس من React
    total_score = (
        auditory +
        visual +
        shared_attention +
        imitation +
        instruction +
        turn_taking +
        play
    )

    # 4️⃣ تحديد المستوى العام بناءً على total_score
    if total_score <= 17:
        global_level = "🔴 مستوى ضعيف لمهارات ما قبل اللغة"
    elif total_score <= 35:
        global_level = "🟡 مستوى متوسط لمهارات ما قبل اللغة"
    else:
        global_level = "🟢 مستوى جيد لمهارات ما قبل اللغة"

    # 5️⃣ الحفظ في قاعدة البيانات
    evaluation = PreLinguisticEvaluation.objects.create(
        eleveur=child,
        total_score=total_score,
        global_level=global_level,
        auditory_score=auditory,
        visual_score=visual,
        shared_attention_score=shared_attention,
        imitation_score=imitation,
        instruction_score=instruction,
        turn_taking_score=turn_taking,
        play_score=play,
    )

    return Response({
        "message": "✅ تم حفظ تقييم مهارات ما قبل اللغة بنجاح!",
        "child": child.Nom_Prenom,
        "total_score": total_score,
        "global_level": global_level,
        "date": evaluation.date,
    }, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def get_prelinguistic_evaluations(request, eleveur_id):
    """📊 عرض كل التقييمات السابقة لطفل في مقياس مهارات ما قبل اللغة"""
    try:
        evaluations = PreLinguisticEvaluation.objects.filter(eleveur__id=eleveur_id).order_by('-date')
    except PreLinguisticEvaluation.DoesNotExist:
        return Response({"message": "❌ لا توجد تقييمات لهذا الطفل بعد."}, status=status.HTTP_404_NOT_FOUND)

    serializer = PreLinguisticEvaluationSerializer(evaluations, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)




from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def login_api(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user is not None:
        return Response({"message": "Login successful", "username": username})
    else:
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(["GET"])
def child_all_evaluations(request, eleveur_id):
    """📊 يعيد **جميع** التقييمات لكل الجوانب مع ترتيبها حسب التاريخ"""

    try:
        child = eleveur.objects.get(id=eleveur_id)
    except eleveur.DoesNotExist:
        return Response({"error": "❌ الطفل غير موجود"}, status=404)

    # ====== 🟦 التقييمات الحسية (كل الجوانب) ======
    sensory_data = {
        "vision": list(VisionEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
        "auditory": list(AuditoryEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
        "tactile": list(TactileEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
        "gustatory": list(GustatoryEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
        "olfactory": list(OlfactoryEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
        "motor": list(MotorEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
        "proprioceptive": list(ProprioceptiveEvaluation.objects.filter(eleveur=child).order_by("-date").values()),
    }

    # ====== 🟧 مقياس ما قبل اللغة ======
    prelinguistic = list(
        PreLinguisticEvaluation.objects.filter(eleveur=child)
        .order_by("-date")
        .values()
    )

    # ====== 🟥 التقييم السلوكي ======
    behavioral = list(
        BehavioralEvaluation.objects.filter(eleveur=child)
        .order_by("-date")
        .values()
    )

    return Response({
        "child": child.Nom_Prenom,
        "sensory": sensory_data,
        "prelinguistic": prelinguistic,
        "behavioral": behavioral,
    })


@api_view(['GET'])
def get_global_history(request, eleveur_id):
    """
    🔹 يعيد كل النتائج الحسية السابقة للطفل مرتبة حسب التاريخ
    """
    evaluations = GlobalEvaluation.objects.filter(eleveur_id=eleveur_id).order_by('-date')

    serializer = GlobalEvaluationSerializer(evaluations, many=True)
    return Response(serializer.data, status=200)

@api_view(['DELETE'])
def delete_global_evaluation(request, pk):
    try:
        evaluation = GlobalEvaluation.objects.get(pk=pk)
        evaluation.delete()
        return Response({"message": "تم حذف التقييم بنجاح"}, status=200)
    except GlobalEvaluation.DoesNotExist:
        return Response({"error": "التقييم غير موجود"}, status=404)

@api_view(["DELETE"])
def delete_sensory(request, pk):
    try:
        obj = SensoryEvaluation.objects.get(id=pk)
        obj.delete()
        return Response({"message": "تم حذف التقييم الحسي"}, status=200)
    except:
        return Response({"error": "غير موجود"}, status=404)


@api_view(["DELETE"])
def delete_preling(request, pk):
    try:
        obj = PreLinguisticEvaluation.objects.get(id=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم ما قبل اللغة"}, status=200)
    except:
        return Response({"error": "غير موجود"}, status=404)


@api_view(["DELETE"])
def delete_behavior(request, pk):
    try:
        obj = BehavioralEvaluation.objects.get(id=pk)
        obj.delete()
        return Response({"message": "تم حذف التقييم السلوكي"}, status=200)
    except:
        return Response({"error": "غير موجود"}, status=404)


@api_view(["DELETE"])
def delete_language(request, pk):
    try:
        obj = LanguageEvaluation.objects.get(id=pk)
        obj.delete()
        return Response({"message": "تم حذف التقييم اللغوي"}, status=200)
    except:
        return Response({"error": "غير موجود"}, status=404)

# 👁️ حذف تقييم البصري
@api_view(["DELETE"])
def delete_vision(request, pk):
    try:
        obj = VisionEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الجانب البصري"}, status=200)
    except VisionEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

# 👂 حذف تقييم السمعي
@api_view(["DELETE"])
def delete_auditory(request, pk):
    try:
        obj = AuditoryEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الجانب السمعي"}, status=200)
    except AuditoryEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

# 🖐️ حذف تقييم اللمسي
@api_view(["DELETE"])
def delete_tactile(request, pk):
    try:
        obj = TactileEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الجانب اللمسي"}, status=200)
    except TactileEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

# 👅 حذف تقييم التذوقي
@api_view(["DELETE"])
def delete_gustatory(request, pk):
    try:
        obj = GustatoryEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الجانب التذوقي"}, status=200)
    except GustatoryEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

# 👃 حذف تقييم الشمي
@api_view(["DELETE"])
def delete_olfactory(request, pk):
    try:
        obj = OlfactoryEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الجانب الشمي"}, status=200)
    except OlfactoryEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

# 🦵 حذف تقييم الحركي
@api_view(["DELETE"])
def delete_motor(request, pk):
    try:
        obj = MotorEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الجانب الحركي"}, status=200)
    except MotorEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

# 🧠 حذف تقييم الحس العميق
@api_view(["DELETE"])
def delete_proprio(request, pk):
    try:
        obj = ProprioceptiveEvaluation.objects.get(pk=pk)
        obj.delete()
        return Response({"message": "تم حذف تقييم الحس العميق"}, status=200)
    except ProprioceptiveEvaluation.DoesNotExist:
        return Response({"error": "غير موجود"}, status=404)

@api_view(["GET"])
def suggestions(request, sense, level):
    activities = Activity.objects.filter(sense=sense, level=level)
    serializer = ActivitySerializer(activities, many=True)
    return Response(serializer.data)
@api_view(["GET"])
def activities_by_sense_level(request, sense, level):
    activities = Activity.objects.filter(sense=sense, level=level)
    serializer = ActivitySerializer(activities, many=True)
    return Response(serializer.data)
