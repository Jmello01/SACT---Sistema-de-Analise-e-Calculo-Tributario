class CalculadoraTributaria:
    @staticmethod
    def calcular_iss(faturamento: float):
        """Calcula o ISS baseado no alí"quota de 5%."""
        # fórmula: $$Imposto = faturamento \times 0.05$$
        return faturamento * 0.05
    
    @staticmethod
    def avaliar_credito(faturamento: float):
        """Lógica de análise de crédito baseada no faturamento"""
        if faturamento > 100000:
            return "Crédito Pré-Aprovado"
        elif faturamento > 50000:
            return "Crédito em análise Manual"
        return "Crédito Negado"