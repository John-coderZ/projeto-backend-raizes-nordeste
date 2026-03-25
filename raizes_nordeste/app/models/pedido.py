import enum
from sqlalchemy import Column, Integer, String, Float, Enum, DateTime
from datetime import datetime
from app.database import Base

class CanalPedido(str, enum.Enum):
    APP = "APP"
    TOTEM = "TOTEM"
    BALCAO = "BALCAO"
    PICKUP = "PICKUP"
    WEB = "WEB"

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, nullable=False)
    canal_pedido = Column(Enum(CanalPedido), nullable=False)
    valor_total = Column(Float, nullable=False)
    status = Column(String, default="AGUARDANDO_PAGAMENTO")
    data_criacao = Column(DateTime, default=datetime.utcnow)