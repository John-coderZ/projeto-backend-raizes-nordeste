from pydantic import BaseModel, Field
from app.models.pedido import CanalPedido
from typing import List, Optional

class ItemPedido(BaseModel):
    produto_id: int
    quantidade: int = Field(gt=0, description="A quantidade deve ser maior que zero")

class PedidoCreate(BaseModel):
    cliente_id: int
    canalPedido: CanalPedido
    itens: List[ItemPedido]
    formaPagamento: str = "MOCK"

class PedidoResponse(BaseModel):
    id: int
    canal_pedido: CanalPedido
    status: str
    valor_total: float

    class Config:
        from_attributes = True