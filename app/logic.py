class MotorTributario:
    """
    Classe responsável pelo processamento de regras de negócio financeiras
    e simulação de cenários da Reforma Tributária (Emenda 132/2023).
    """

    @staticmethod
    def calcular_iss_legado(faturamento: float):
        """Calcula o ISS atual baseado na alíquota padrão de 5%."""
        return faturamento * 0.05

    @staticmethod
    def calcular_iva_dual(faturamento: float):
        """
        Simula o novo regime de IVA Dual:
        CBS (Federal - 8.8%) + IBS (Estadual/Municipal - 17.7%)
        Total estimado: 26.5%
        """
        cbs = faturamento * 0.088
        ibs = faturamento * 0.177
        return {
            "cbs": round(cbs, 2),
            "ibs": round(ibs, 2),
            "total_iva": round(cbs + ibs, 2)
        }

    def simular_impacto(self, faturamento: float):
        """Compara o cenário atual com o cenário pós-reforma."""
        atual = self.calcular_iss_legado(faturamento)
        novo = self.calcular_iva_dual(faturamento)["total_iva"]
        diferenca = novo - atual
        
        return {
            "cenario_atual": atual,
            "cenario_reforma": novo,
            "impacto_financeiro": round(diferenca, 2),
            "analise": "Aumento de Carga" if diferenca > 0 else "Redução de Carga"
        }

    @staticmethod
    def avaliar_credito(faturamento: float):
        """Regra de negócio para liberação de crédito para investimentos em transição fiscal."""
        if faturamento > 100000:
            return "Crédito Pré-Aprovado (Especial)"
        elif faturamento > 50000:
            return "Análise de Garantias Necessária"
        return "Crédito Não Disponível para o Perfil"