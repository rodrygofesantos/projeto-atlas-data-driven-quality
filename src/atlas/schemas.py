from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ModuloOut(ORMModel):
    id: int
    nome: str
    criticidade: str


class UsuarioCreate(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=180)


class UsuarioOut(ORMModel):
    id: int
    nome: str
    email: str


class SolicitacaoCreate(BaseModel):
    titulo: str = Field(min_length=5, max_length=180)
    modulo_id: int


class SolicitacaoOut(ORMModel):
    id: int
    titulo: str
    status: str
    modulo_id: int
    criada_em: datetime


class PagamentoCreate(BaseModel):
    solicitacao_id: int
    valor: Decimal = Field(gt=0)


class PagamentoOut(ORMModel):
    id: int
    solicitacao_id: int
    valor: Decimal
    status: str


class NotificacaoCreate(BaseModel):
    solicitacao_id: int
    canal: str = Field(pattern=r"^(email|sms|sistema)$")


class NotificacaoOut(ORMModel):
    id: int
    solicitacao_id: int
    canal: str
    enviada: bool


class ReleaseOut(ORMModel):
    id: int
    versao: str
    data_release: date


class DefeitoOut(ORMModel):
    id: int
    modulo_id: int
    release_id: int
    ambiente: str
    severidade: str


class RiscoModulo(BaseModel):
    modulo: str
    release: str
    indice_didatico: float
    nivel: str
    evidencias: list[str]
    aviso: str = "Índice didático de priorização; não é um modelo preditivo validado."
