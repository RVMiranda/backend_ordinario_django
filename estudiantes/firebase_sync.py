from firebase_admin import db

def sync_estudiante_to_firebase(est):
    ref = db.reference(f"estudiantes/{est.firebase_key}")
    
    # --- DEBUGGING: Veamos qué tiene Django en la panza ---
    print(f"🧐 DEBUG ESTUDIANTE ID: {est.pk}")
    print(f"   -> Nombre en BD: '{est.nombre}'")
    print(f"   -> Username: '{est.usuario.username}'")

    # LOGICA MEJORADA:
    # 1. Obtenemos el nombre y le quitamos espacios vacíos alrededor (.strip())
    # 2. Si después de limpiar queda algo, usamos eso. Si no, fallback al usuario.
    nombre_final = est.nombre.strip() if est.nombre and est.nombre.strip() else (est.usuario.get_full_name() or est.usuario.username)
    
    print(f"   -> Nombre FINAL a enviar: '{nombre_final}'")

    data = {
        "nombre": nombre_final,
        "correo": est.correo,
        "matricula": est.matricula,
        "institucion": est.institucion.firebase_key,
        "carrera": est.carrera,
    }

    # Usamos update para no borrar las materias/promedio
    ref.update(data)
    print("✅ Sincronización enviada a Firebase.")