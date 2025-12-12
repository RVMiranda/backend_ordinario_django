from firebase_admin import db

def sync_user_to_firebase(user, plain_password=None):
    ref = db.reference(f"auth/{user.id}")
    
    # 1. Preparamos los datos básicos (sin password)
    data = {
        "correo": user.email,
        "rol": user.role,
        "institucion": user.institucion,
        "username": user.username 
    }
    
    # 2. Solo si escribiste una contraseña NUEVA, la agregamos al paquete
    if plain_password:
        data["password"] = plain_password
        
    # 3. EL CAMBIO MÁGICO: Usamos 'update' en lugar de 'set'
    # 'update' modifica solo lo que le mandas y RESPETA lo que ya estaba (la password vieja)
    ref.update(data)