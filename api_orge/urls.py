from django.contrib import admin
from django.urls import path, include
from api_orge import views
from api_orge.views import (
    eleveurView,TactileEvaluationView,GustatoryEvaluationView,
    VisionEvaluationView,  # ✅ نفس الاسم كما في views.py
    save_vision_evaluation,
    MotorEvaluationView,ProprioceptiveEvaluationView,
    save_motor_evaluation,
    list_motor_evaluations,
    AuditoryEvaluationView,
    save_auditory,GlobalEvaluationView,
    calculate_global_evaluation,BehavioralEvaluationView,save_behavioral_evaluation,login_api,get_global_history,delete_global_evaluation,delete_sensory,delete_preling,delete_behavior,delete_language,delete_vision,delete_auditory,delete_tactile,delete_gustatory,delete_olfactory,delete_motor,delete_proprio,activities_by_sense_level
)
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# 🔹 إنشاء الراوتر
route = routers.DefaultRouter()
route.register('eleveurapi', eleveurView)
route.register(r'vision-evaluation', VisionEvaluationView, basename='vision-evaluation')  # ✅ مطابق تمامًا
route.register(r'motor-evaluation', MotorEvaluationView, basename='motor-evaluation')
route.register(r'auditory', AuditoryEvaluationView, basename='auditory')
route.register(r'olfactory-list', AuditoryEvaluationView, basename='olfactory-list')
route.register('save-tactile', TactileEvaluationView)
route.register('vision', VisionEvaluationView)  # ✅ مطابق تمامًا#
route.register('proprio', ProprioceptiveEvaluationView)
route.register('gustato', GustatoryEvaluationView)
route.register(r'globalevaluations',GlobalEvaluationView, basename='global-evaluation')
route.register('behavioral',BehavioralEvaluationView,basename='behavioral')



urlpatterns = [
    path('', include(route.urls)),
    path('api/', include(route.urls)),

    # 🔹 المسارات المخصصة

    path('save-vision/', save_vision_evaluation, name='save_vision'),

    path('save-motor/', save_motor_evaluation, name='save_motor'),
    path('api/motor/list/', list_motor_evaluations, name='list_motor'),

    path('save-auditory/', save_auditory, name='save_auditory'),
   # path('api/auditory/eleveur/<int:eleveur_id>/', auditory_by_eleveur, name='auditory_by_eleveur'),

    path('delete-child/<int:eleveur_id>/', views.delete_child, name="delete-child"),
    path("global-evaluation/delete/<int:pk>/", delete_global_evaluation, name="delete-global-evaluation"),

    path('save-gustatory/', views.save_gustatory, name='save_gustatory'),

    path('save-proprioceptive/', views.save_proprioceptive, name='save_proprioceptive'),

    path('save-olfactory/', views.save_olfactory, name='save_olfactory'),
    path('olfactory-list/', views.list_olfactory_evaluations, name='list_olfactory'),

    path('calculate-global/', calculate_global_evaluation, name='calculate-global'),
    path("child-summary/", views.child_evaluation_summary, name="child-summary"),


    path("child-evaluations/<int:eleveur_id>/", views.child_all_evaluations),

    path("global-history/<int:eleveur_id>/",get_global_history),


    path('behavioral-evaluation/', views.save_behavioral_evaluation, name='save_behavioral_evaluation'),
    path('save-behavioral-evaluation/', views.save_behavioral_evaluation, name='save_behavioral_evaluation'),
    path('behavioral-evaluation/<int:eleveur_id>/', views.get_behavioral_evaluations,name='get_behavioral_evaluations'),
    path('save-prelinguistic-evaluation/', views.save_prelinguistic_evaluation, name='save_prelinguistic_evaluation'),
    path('get-prelinguistic-evaluations/<int:eleveur_id>/', views.get_prelinguistic_evaluations, name='get_prelinguistic_evaluations'),


    path("login/", login_api, name="login_api"),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),


    path("sensory/delete/<int:pk>/", delete_sensory),
    path("preling/delete/<int:pk>/", delete_preling),
    path("behavior/delete/<int:pk>/", delete_behavior),
    path("language/delete/<int:pk>/", delete_language),



    # 🟦 المسارات الخاصة بكل جانب حسّي

    path("vision/delete/<int:pk>/", delete_vision),
    path("auditory/delete/<int:pk>/", delete_auditory),
    path("tactile/delete/<int:pk>/", delete_tactile),
    path("gustatory/delete/<int:pk>/", delete_gustatory),
    path("olfactory/delete/<int:pk>/", delete_olfactory),
    path("motor/delete/<int:pk>/", delete_motor),
    path("proprio/delete/<int:pk>/", delete_proprio),




    path("activities/<str:sense>/<str:level>/", activities_by_sense_level),

]


