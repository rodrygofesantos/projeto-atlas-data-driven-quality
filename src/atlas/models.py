from datetime import UTC, date, datetime
from decimal import Decimal

from sqlalchemy import Boolean, Date, DateTime, Float, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from atlas.database import Base


class Modulo(Base):
    __tablename__ = "modulos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(60), unique=True, index=True)
    criticidade: Mapped[str] = mapped_column(String(20))


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(180), unique=True)


class Solicitacao(Base):
    __tablename__ = "solicitacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(180))
    status: Mapped[str] = mapped_column(String(30), default="aberta")
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"))
    criada_em: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC))
    modulo: Mapped[Modulo] = relationship()


class Pagamento(Base):
    __tablename__ = "pagamentos"

    id: Mapped[int] = mapped_column(primary_key=True)
    solicitacao_id: Mapped[int] = mapped_column(ForeignKey("solicitacoes.id"))
    valor: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[str] = mapped_column(String(30), default="pendente")


class Notificacao(Base):
    __tablename__ = "notificacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    solicitacao_id: Mapped[int] = mapped_column(ForeignKey("solicitacoes.id"))
    canal: Mapped[str] = mapped_column(String(30))
    enviada: Mapped[bool] = mapped_column(Boolean, default=False)


class Evento(Base):
    __tablename__ = "eventos"

    id: Mapped[int] = mapped_column(primary_key=True)
    tipo: Mapped[str] = mapped_column(String(50))
    ocorrido_em: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC))
    detalhe: Mapped[str] = mapped_column(String(240))


class Release(Base):
    __tablename__ = "releases"

    id: Mapped[int] = mapped_column(primary_key=True)
    versao: Mapped[str] = mapped_column(String(20), unique=True)
    data_release: Mapped[date] = mapped_column(Date)


class CommitMetrica(Base):
    __tablename__ = "commits"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"), index=True)
    release_id: Mapped[int] = mapped_column(ForeignKey("releases.id"), index=True)
    quantidade: Mapped[int] = mapped_column(Integer)
    linhas_adicionadas: Mapped[int] = mapped_column(Integer)
    linhas_removidas: Mapped[int] = mapped_column(Integer)
    arquivos_alterados: Mapped[int] = mapped_column(Integer)
    desenvolvedores: Mapped[int] = mapped_column(Integer)


class Defeito(Base):
    __tablename__ = "defeitos"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"), index=True)
    release_id: Mapped[int] = mapped_column(ForeignKey("releases.id"), index=True)
    ambiente: Mapped[str] = mapped_column(String(20))
    severidade: Mapped[str] = mapped_column(String(20))


class ExecucaoTeste(Base):
    __tablename__ = "execucoes_testes"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"), index=True)
    release_id: Mapped[int] = mapped_column(ForeignKey("releases.id"), index=True)
    testes_executados: Mapped[int] = mapped_column(Integer)
    testes_falhos: Mapped[int] = mapped_column(Integer)
    testes_instaveis: Mapped[int] = mapped_column(Integer)


class Cobertura(Base):
    __tablename__ = "cobertura"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"), index=True)
    release_id: Mapped[int] = mapped_column(ForeignKey("releases.id"), index=True)
    percentual: Mapped[float] = mapped_column(Float)


class Incidente(Base):
    __tablename__ = "incidentes"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"), index=True)
    release_id: Mapped[int] = mapped_column(ForeignKey("releases.id"), index=True)
    severidade: Mapped[str] = mapped_column(String(20))


class MetricaRepositorio(Base):
    __tablename__ = "metricas_repositorio"

    id: Mapped[int] = mapped_column(primary_key=True)
    modulo_id: Mapped[int] = mapped_column(ForeignKey("modulos.id"), index=True)
    release_id: Mapped[int] = mapped_column(ForeignKey("releases.id"), index=True)
    churn: Mapped[int] = mapped_column(Integer)
    defeitos_pre_release: Mapped[int] = mapped_column(Integer)
    defeitos_producao: Mapped[int] = mapped_column(Integer)
    cobertura_percentual: Mapped[float] = mapped_column(Float)
    complexidade_media: Mapped[float] = mapped_column(Float)
    testes_instaveis: Mapped[int] = mapped_column(Integer)
    incidentes_30d: Mapped[int] = mapped_column(Integer)
    defeitos_proxima_release: Mapped[int | None] = mapped_column(Integer, nullable=True)
