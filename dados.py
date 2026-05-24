"""Organização dos dados da colônia (hash table + dicionários hierárquicos)."""

from estruturas import HashTable


LIMIAR_CONSUMO_ALTO = 60


def criar_hierarquia_colonia():
    """Monta a hierarquia de subsistemas da colônia (dict aninhado)."""
    return {
        "sistema_energetico": {
            "solar": {"tipo": "renovavel", "ativo": True},
            "eolico": {"tipo": "renovavel", "ativo": True},
        },
        "sistema_ambiental": {
            "clima": {"vento": 0, "temperatura_externa": 0},
            "operacional": {"modulos": []},
        },
    }


def criar_tabela_sensores(energia, consumo, clima, reserva=0):
    """Armazena leituras dos sensores em tabela hash."""
    tabela = HashTable()
    tabela.inserir("energia", energia)
    tabela.inserir("consumo", consumo)
    tabela.inserir("reserva", reserva)
    tabela.inserir("vento", clima.get("vento", 0))
    tabela.inserir("temperatura_externa", clima.get("temperatura_externa", 0))
    return tabela


def criar_historico_eolico():
    """Histórico de vento x energia eólica (listas pareadas)."""
    return {
        "vento": [8, 10, 12],
        "energia_eolica": [20, 25, 30],
    }


def obter_subsistema(hierarquia, caminho):
    """
    Navega na hierarquia da colônia por caminho sequencial.
    Exemplo: obter_subsistema(hierarquia, ["sistema_energetico", "eolico"])
    """
    atual = hierarquia
    for nome in caminho:
        if not isinstance(atual, dict) or nome not in atual:
            return None
        atual = atual[nome]
    return atual


def montar_dados_colonia(energia, consumo, clima, reserva=0):
    """Integra tabela hash, hierarquia e histórico em um único pacote de dados."""
    hierarquia = criar_hierarquia_colonia()
    tabela = criar_tabela_sensores(energia, consumo, clima, reserva)

    eolico = obter_subsistema(hierarquia, ["sistema_energetico", "eolico"])
    if eolico is not None:
        eolico["vento_atual"] = clima.get("vento", 0)

    clima_sub = obter_subsistema(hierarquia, ["sistema_ambiental", "clima"])
    if clima_sub is not None:
        clima_sub["vento"] = clima.get("vento", 0)
        clima_sub["temperatura_externa"] = clima.get("temperatura_externa", 0)

    return {
        "tabela": tabela,
        "hierarquia": hierarquia,
        "historico": criar_historico_eolico(),
        "energia": energia,
        "consumo": consumo,
        "reserva": reserva,
        "clima": clima,
    }
