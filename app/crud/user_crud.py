from sqlalchemy.orm import Session
from models import user as models_user
from schemas import user as schemas_user

def create(db: Session, user: schemas_user.UserCreate):
    """
    Crea un nuevo usuario
    """
    db_user = models_user.User(email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, email: str):
    """
    Busca un usuario por su email.
    """
    return db.query(models_user.User).filter(models_user.User.email == email).first()

def get_or_create(db: Session, email: str):
    """
    Busca un usuario por su email. Si no existe, lo crea.
    """
    db_user = get_user(db=db, email=email)
    if db_user:
        return db_user
    
    # Llama a la función 'create' separada
    return create(db=db, user=schemas_user.UserCreate(email=email))