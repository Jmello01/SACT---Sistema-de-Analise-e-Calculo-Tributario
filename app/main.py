import io
import csv
import logging
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from .database import inicializar_banco, conectar
from .logic import MotorTributario
from .schemas import EmpresaCreate, RespostaAnalise

# Configuração de Logs de Auditoria (Essencial para clientes como BTG)
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - AUDITORIA: %(message)s'
)

app = FastAPI(title="SACT - Intelligence & Tax Reform Edition")

# Inicializa o banco de dados com a nova estrutura de transição
inicializar_banco()

@app.post("/empresas/", status_code=201)
def cadastrar_empresa(empresa: EmpresaCreate):
    try:
        conn = conectar()
        cursor = conn.cursor()
        # Note que o schema do banco agora inclui o regime_tributario
        cursor.execute(
            'INSERT INTO empresas (cnpj, nome_fantasia, faturamento_anual) VALUES (?, ?, ?)', 
            (empresa.cnpj, empresa.nome_fantasia, empresa.faturamento_anual)
        )
        conn.commit()
        conn.close()
        logging.info(f"Empresa {empresa.nome_fantasia} cadastrada com sucesso.")
        return {"status": "sucesso", "cnpj": empresa.cnpj}
    except Exception as e:
        logging.error(f"Falha ao cadastrar empresa: {e}")
        raise HTTPException(status_code=500, detail="Erro interno ao processar cadastro.")

@app.get("/analise/{cnpj}")
def obter_analise_completa(cnpj: str):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT nome_fantasia, faturamento_anual FROM empresas WHERE cnpj = ?', (cnpj,))
    res = cursor.fetchone()
    conn.close()
    
    if not res:
        logging.warning(f"Tentativa de acesso a CNPJ inexistente: {cnpj}")
        raise HTTPException(status_code=404, detail="CNPJ não encontrado na base de consultoria.")
    
    nome, faturamento = res
    motor = MotorTributario()
    simulacao = motor.simular_impacto(faturamento)
    
    logging.info(f"Análise de impacto gerada para {nome} ({cnpj}).")
    
    return {
        "empresa": nome,
        "faturamento_base": faturamento,
        "simulacao_reforma": simulacao,
        "score_credito": motor.avaliar_credito(faturamento)
    }

@app.get("/exportar-consultoria/")
def exportar_excel():
    """Gera um relatório CSV formatado para leitura imediata no Excel (Padrão BR)."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT cnpj, nome_fantasia, faturamento_anual FROM empresas")
    dados = cursor.fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output, delimiter=';') # Ponto e vírgula para Excel PT-BR
    
    # Cabeçalho estratégico para consultoria
    writer.writerow(['CNPJ', 'NOME', 'FATURAMENTO', 'ISS (ANTIGO)', 'IVA DUAL (REFORMA)', 'IMPACTO'])
    
    motor = MotorTributario()
    for linha in dados:
        cnpj, nome, fat = linha
        simulacao = motor.simular_impacto(fat)
        writer.writerow([
            cnpj, nome, fat, 
            simulacao['cenario_atual'], 
            simulacao['cenario_reforma'], 
            simulacao['impacto_financeiro']
        ])
    
    logging.info("Relatório de consultoria exportado pelo usuário.")
    
    output.seek(0)
    return StreamingResponse(
        io.BytesIO(output.getvalue().encode('utf-8-sig')), # Suporte a acentos no Excel
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=relatorio_reforma_tributaria.csv"}
    )