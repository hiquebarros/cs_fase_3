"""Regras de decisão com álgebra booleana."""

from dados import LIMIAR_CONSUMO_ALTO

SISTEMAS_ESSENCIAIS = ["suporte_vida", "comunicacao"]
SISTEMAS_NAO_ESSENCIAIS = ["laboratorio", "entretenimento", "iluminacao_externa"]

LIMIAR_ENERGIA_BAIXA = 50
LIMIAR_PREVISAO_BAIXA = 25


def energia_baixa(energia):
    return energia < LIMIAR_ENERGIA_BAIXA


def consumo_alto(consumo):
    return consumo > LIMIAR_CONSUMO_ALTO


def previsao_desfavoravel(previsao):
    return previsao < LIMIAR_PREVISAO_BAIXA


def priorizar_sistemas(energia_baixa_flag):
    """
    Mantém sistemas essenciais ligados e desliga não essenciais se necessário.
    Retorna dict com status por categoria.
    """
    if energia_baixa_flag:
        return {
            "essenciais": {s: "ligado" for s in SISTEMAS_ESSENCIAIS},
            "nao_essenciais": {s: "desligado" for s in SISTEMAS_NAO_ESSENCIAIS},
        }
    return {
        "essenciais": {s: "ligado" for s in SISTEMAS_ESSENCIAIS},
        "nao_essenciais": {s: "ligado" for s in SISTEMAS_NAO_ESSENCIAIS},
    }


def avaliar_decisao(energia, consumo, previsao_eolica=None):
    """
    Aplica regras lógicas e retorna lista de ações.
    Usa operadores booleanos (and, or, not) sobre predicados.
    """
    acoes = []

    eb = energia_baixa(energia)
    ca = consumo_alto(consumo)
    pd = previsao_desfavoravel(previsao_eolica) if previsao_eolica is not None else False

    if eb and ca and pd:
        acoes.append("ALERTA CRÍTICO: energia baixa, consumo alto e previsão desfavorável")

    if eb and ca:
        acoes.append("AÇÃO: ativar modo economia")

    if eb:
        acoes.append("ALERTA: reduzir consumo")

    prioridade = priorizar_sistemas(eb)
    if eb:
        acoes.append(
            "PRIORIDADE: manter "
            + ", ".join(prioridade["essenciais"].keys())
            + " ligados; desligar sistemas não essenciais"
        )

    if not acoes:
        acoes.append("INFO: operação normal")

    return acoes
