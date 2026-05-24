"""Regressão linear simples (mínimos quadrados, implementação manual)."""


def calcular_regressao_linear(x_valores, y_valores):
    """
    Calcula reta y = a*x + b por mínimos quadrados.
    Retorna (a, b).
    """
    n = len(x_valores)
    if n == 0 or n != len(y_valores):
        return 0, 0

    soma_x = sum(x_valores)
    soma_y = sum(y_valores)
    soma_xy = sum(x * y for x, y in zip(x_valores, y_valores))
    soma_x2 = sum(x * x for x in x_valores)

    denominador = n * soma_x2 - soma_x * soma_x
    if denominador == 0:
        return 0, soma_y / n

    a = (n * soma_xy - soma_x * soma_y) / denominador
    b = (soma_y - a * soma_x) / n
    return a, b


def prever_energia_eolica(historico, vento_atual):
    """Estima geração eólica a partir do vento usando regressão linear."""
    vento = historico["vento"]
    energia = historico["energia_eolica"]
    a, b = calcular_regressao_linear(vento, energia)
    previsao = a * vento_atual + b
    return int(previsao)
