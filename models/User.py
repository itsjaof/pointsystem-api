import bcrypt
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum
import enum

db = SQLAlchemy()

class RoleEnum(enum.Enum):
    admin = 'admin'
    employee = 'employee'

class StatusEnum(enum.Enum):
    Ativo = 'Ativo'
    Inativo = 'Inativo'

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum(RoleEnum), default=RoleEnum.employee)
    position = db.Column(db.String(100))
    status = db.Column(db.Enum(StatusEnum), default=StatusEnum.Ativo)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp(), nullable=False)
    updated_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp(), onupdate=db.func.current_timestamp(), nullable=False)

    def __repr__(self):
        return f'<User {self.name}>'

    # Função para verificar se a palavra-passe inserida corresponde ao hash
    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))

    # Função para criar um hash da palavra-passe
    @staticmethod
    def hash_password(password):
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role.name,
            'position': self.position,
            'status': self.status.name,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'password': self.password
        }
