from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from atlas.database import get_db
from atlas.models import Defeito, Modulo, Notificacao, Pagamento, Release, Solicitacao, Usuario
from atlas.schemas import (
    DefeitoOut,
    ModuloOut,
    NotificacaoCreate,
    NotificacaoOut,
    PagamentoCreate,
    PagamentoOut,
    ReleaseOut,
    RiscoModulo,
    SolicitacaoCreate,
    SolicitacaoOut,
    UsuarioCreate,
    UsuarioOut,
)
from atlas.services import resumo_risco_ultima_release

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "projeto": "Atlas"}


@router.get("/modulos", response_model=list[ModuloOut])
def listar_modulos(db: Session = Depends(get_db)) -> list[Modulo]:
    return list(db.scalars(select(Modulo).order_by(Modulo.nome)))


@router.post("/usuarios", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def criar_usuario(dados: UsuarioCreate, db: Session = Depends(get_db)) -> Usuario:
    usuario = Usuario(**dados.model_dump())
    db.add(usuario)
    try:
        db.commit()
    except IntegrityError as erro:
        db.rollback()
        raise HTTPException(status_code=409, detail="E-mail já cadastrado") from erro
    db.refresh(usuario)
    return usuario


@router.get("/usuarios", response_model=list[UsuarioOut])
def listar_usuarios(db: Session = Depends(get_db)) -> list[Usuario]:
    return list(db.scalars(select(Usuario).order_by(Usuario.nome)))


@router.post("/solicitacoes", response_model=SolicitacaoOut, status_code=201)
def criar_solicitacao(dados: SolicitacaoCreate, db: Session = Depends(get_db)) -> Solicitacao:
    if db.get(Modulo, dados.modulo_id) is None:
        raise HTTPException(status_code=404, detail="Módulo não encontrado")
    solicitacao = Solicitacao(**dados.model_dump())
    db.add(solicitacao)
    db.commit()
    db.refresh(solicitacao)
    return solicitacao


@router.get("/solicitacoes", response_model=list[SolicitacaoOut])
def listar_solicitacoes(db: Session = Depends(get_db)) -> list[Solicitacao]:
    return list(db.scalars(select(Solicitacao).order_by(Solicitacao.id)))


@router.post("/pagamentos", response_model=PagamentoOut, status_code=201)
def criar_pagamento(dados: PagamentoCreate, db: Session = Depends(get_db)) -> Pagamento:
    if db.get(Solicitacao, dados.solicitacao_id) is None:
        raise HTTPException(status_code=404, detail="Solicitação não encontrada")
    pagamento = Pagamento(**dados.model_dump())
    db.add(pagamento)
    db.commit()
    db.refresh(pagamento)
    return pagamento


@router.post("/notificacoes", response_model=NotificacaoOut, status_code=201)
def criar_notificacao(dados: NotificacaoCreate, db: Session = Depends(get_db)) -> Notificacao:
    if db.get(Solicitacao, dados.solicitacao_id) is None:
        raise HTTPException(status_code=404, detail="Solicitação não encontrada")
    notificacao = Notificacao(**dados.model_dump(), enviada=True)
    db.add(notificacao)
    db.commit()
    db.refresh(notificacao)
    return notificacao


@router.get("/notificacoes", response_model=list[NotificacaoOut])
def listar_notificacoes(db: Session = Depends(get_db)) -> list[Notificacao]:
    return list(db.scalars(select(Notificacao).order_by(Notificacao.id)))


@router.get("/releases", response_model=list[ReleaseOut])
def listar_releases(db: Session = Depends(get_db)) -> list[Release]:
    return list(db.scalars(select(Release).order_by(Release.data_release)))


@router.get("/defeitos", response_model=list[DefeitoOut])
def listar_defeitos(ambiente: str | None = None, db: Session = Depends(get_db)) -> list[Defeito]:
    consulta = select(Defeito).order_by(Defeito.id)
    if ambiente:
        consulta = consulta.where(Defeito.ambiente == ambiente)
    return list(db.scalars(consulta))


@router.get("/qualidade/resumo-risco", response_model=list[RiscoModulo])
def resumo_risco(db: Session = Depends(get_db)) -> list[RiscoModulo]:
    return resumo_risco_ultima_release(db)
