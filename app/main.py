from fastapi import FastAPI, HTTPException
from .database import inicializar_banco, conectar
from .logic import CalculadoraTributaria
from .schemas import EmpresaCreate, RespostaAnalise

app = FastAPI(title="SACT - MB Finance Edition")

inicializar_banco()

@app.post("/empresas/", status_code=201)
def cadastrar_empresa(empresa: EmpresaCreate):
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO empresas (cnpj, nome_fantasia, faturamento_anual) VALUES (?, ?, ?)', 
                       (empresa.cnpj, empresa.nome_fantasia, empresa.faturamento_anual))
        conn.commit()
        conn.close() # Lembre-se de fechar a conexão!
        return {"status": "sucesso", "mensagem": f"Empresa {empresa.nome_fantasia} cadastrada!"}
    except Exception as e:
        # AQUI ESTÁ O SEGREDO! Vamos imprimir o erro no terminal para investigar
        print(f"ERRO DE BANCO DE DADOS: {e}") 
        raise HTTPException(status_code=500, detail=f"Erro ao salvar empresa: {e}") # Mostra no Swagger

@app.get("/analise/{cnpj:path}", response_model=RespostaAnalise)
def obter_analise(cnpj: str):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT nome_fantasia, faturamento_anual FROM empresas WHERE cnpj = ?', (cnpj,))
    res = cursor.fetchone()
    
    if not res:
        # Tratamento de erro 404 para dados não encontrados
        raise HTTPException(status_code=404, detail="Empresa não encontrada")
    
    nome, faturamento = res
    return {
        "empresa": nome,
        "imposto_devido": CalculadoraTributaria.calcular_iss(faturamento),
        "status_credito": CalculadoraTributaria.avaliar_credito(faturamento)
    }