from pydantic import BaseModel

class EmpresaCreate(BaseModel):
    cnpj: str
    nome_fantasia: str
    faturamento_anual: float

class RespostaAnalise(BaseModel): 
    empresa: str
    imposto_devido: float
    status_credito: str