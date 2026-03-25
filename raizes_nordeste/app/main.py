import sys
import os
# Jumper para o Python achar os módulos locais
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Optional, List # Adicionado para não dar erro no GET
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm # Adicionado para o login

# Importações internas
from app.database import engine, Base, get_db, SessionLocal 
from app.models.pedido import Pedido, CanalPedido
from app.models.user import User as UserModel
from app.schemas.pedido import PedidoCreate, PedidoResponse
from app.core.security import create_access_token, verify_password, get_password_hash

# Cria as tabelas automaticamente
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Rede Raízes do Nordeste - API Back-End")

# --- ROTAS DE PEDIDOS ---

@app.post("/pedidos", response_model=PedidoResponse, status_code=status.HTTP_201_CREATED)
def criar_pedido(pedido_in: PedidoCreate, db: Session = Depends(get_db)):
    valor_calculado = len(pedido_in.itens) * 25.50
    
    if pedido_in.cliente_id == 999:
        status_inicial = "PAGAMENTO_RECUSADO"
    else:
        status_inicial = "COZINHA"

    novo_pedido = Pedido(
        cliente_id=pedido_in.cliente_id,
        canal_pedido=pedido_in.canalPedido,
        valor_total=valor_calculado,
        status=status_inicial
    )
    
    db.add(novo_pedido)
    db.commit()
    db.refresh(novo_pedido)
    return novo_pedido

@app.get("/pedidos", response_model=List[PedidoResponse])
def listar_pedidos(canal: Optional[CanalPedido] = None, db: Session = Depends(get_db)):
    query = db.query(Pedido)
    if canal:
        query = query.filter(Pedido.canal_pedido == canal)
    return query.all()

# --- AUTENTICAÇÃO E STARTUP ---

@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    admin = db.query(UserModel).filter(UserModel.email == "admin@raizes.com").first()
    if not admin:
        hashed_pw = get_password_hash("admin123")
        db.add(UserModel(nome="Admin Raizes", email="admin@raizes.com", hashed_password=hashed_pw, role="ADMIN"))
        db.commit()
    db.close()

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="E-mail ou senha incorretos")
    
    access_token = create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": access_token, "token_type": "bearer"}