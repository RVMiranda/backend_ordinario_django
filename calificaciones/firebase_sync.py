import firebase_admin
from firebase_admin import credentials, db
from django.conf import settings
from django.db.models import Avg

def get_db_root():
    if not firebase_admin._apps:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
        firebase_admin.initialize_app(cred, {
            "databaseURL": settings.FIREBASE_DB_URL
        })
    return db

def sync_calificacion_to_firebase(instance):
    """
    Guarda la calificación y actualiza el PROMEDIO GENERAL DEL ALUMNO.
    """
    root = get_db_root()
    
    # Datos clave
    est_key = instance.estudiante.firebase_key  # est_001
    mat_key = instance.materia.id_materia     # mat_001
    grade = instance.calificacion             # 95
    
    # 1. Guardar la calificación individual (ruta: calificaciones/est_001/mat_001)
    root.reference(f"calificaciones/{est_key}/{mat_key}").set(grade)
    
    # 2. Registrar que el alumno cursa esa materia (ruta: estudiantes/est_001/materias/mat_001)
    root.reference(f"estudiantes/{est_key}/materias/{mat_key}").set(True)
    
    # 3. Registrar la calificación en la materia (para el profesor)
    root.reference(f"materias/{mat_key}/calificaciones/{est_key}").set(grade)
    
    # ---------------------------------------------------------
    # 4. CALCULAR PROMEDIO GENERAL DEL ALUMNO (GPA)
    # ---------------------------------------------------------
    CalificacionModel = instance.__class__
    
    # Filtramos por ESTUDIANTE, no por materia
    resultado = CalificacionModel.objects.filter(estudiante=instance.estudiante).aggregate(Avg('calificacion'))
    promedio_alumno = resultado['calificacion__avg'] or 0
    
    # Guardamos el promedio DENTRO del nodo del estudiante
    # Ruta: estudiantes/est_001/promedio = 92.5
    root.reference(f"estudiantes/{est_key}/promedio").set(float(promedio_alumno))
    
    print(f"✅ Promedio actualizado para {est_key}: {promedio_alumno}")


def delete_calificacion_from_firebase(instance):
    root = get_db_root()
    est_key = instance.estudiante.firebase_key
    mat_key = instance.materia.id_materia
    
    # 1. Borrar rastros
    root.reference(f"calificaciones/{est_key}/{mat_key}").delete()
    root.reference(f"estudiantes/{est_key}/materias/{mat_key}").delete()
    root.reference(f"materias/{mat_key}/calificaciones/{est_key}").delete()
    
    # 2. RECALCULAR PROMEDIO DEL ALUMNO
    CalificacionModel = instance.__class__
    
    # Buscamos las calificaciones que le quedan al alumno
    resultado = CalificacionModel.objects.filter(estudiante=instance.estudiante).aggregate(Avg('calificacion'))
    promedio_alumno = resultado['calificacion__avg'] or 0
    
    # Actualizamos
    root.reference(f"estudiantes/{est_key}/promedio").set(float(promedio_alumno))
    
    print(f"🗑️ Calificación borrada. Nuevo promedio de {est_key}: {promedio_alumno}")