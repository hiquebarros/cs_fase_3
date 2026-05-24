"""Análise do uso de energia da colônia."""


def analisar_energia(geracao, consumo, reserva=0):
    """
    Compara geração, consumo e reserva.
    Retorna mensagem de alerta ou sugestão.
    """
    if consumo > geracao:
        return "ALERTA: consumo maior que geração"

    if geracao > consumo:
        excedente = geracao - consumo
        if reserva > 0 and excedente <= reserva:
            return "SUGESTÃO: energia equilibrada, reserva disponível"
        return "SUGESTÃO: armazenar energia excedente"

    return "INFO: geração e consumo equilibrados"
