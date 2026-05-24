"""Sistema integrado da colônia Aurora Siger — orquestração principal."""

from dados import montar_dados_colonia, obter_subsistema
from decisao import avaliar_decisao
from energia import analisar_energia
from previsao import prever_energia_eolica


def processar_colonia(energia, consumo, clima, reserva=0, geracao=None):
    """
    Fluxo completo: organizar dados → prever → analisar energia → decidir.
    """
    if geracao is None:
        geracao = energia

    dados = montar_dados_colonia(energia, consumo, clima, reserva)

    vento_atual = dados["tabela"].buscar("vento")
    previsao = prever_energia_eolica(dados["historico"], vento_atual)

    analise = analisar_energia(geracao, consumo, reserva)
    acoes = avaliar_decisao(energia, consumo, previsao)

    subsistema_eolico = obter_subsistema(
        dados["hierarquia"], ["sistema_energetico", "eolico"]
    )

    return {
        "dados": dados,
        "subsistema_eolico": subsistema_eolico,
        "previsao_eolica": previsao,
        "analise_energia": analise,
        "acoes": acoes,
    }


def exibir_resultado(resultado):
    """Exibe saídas do sistema de forma legível."""
    print(f"Previsão de energia eólica: {resultado['previsao_eolica']}")
    print(f"Análise de energia: {resultado['analise_energia']}")
    print("Decisões:")
    for acao in resultado["acoes"]:
        print(f"  - {acao}")


def executar_casos_referencia():
    """Executa os quatro casos de teste do enunciado."""
    print("=" * 60)
    print("CASO 1 — Decisão: energia=40, consumo=70")
    print("=" * 60)
    r1 = processar_colonia(
        energia=40,
        consumo=70,
        clima={"vento": 11, "temperatura_externa": -60},
    )
    exibir_resultado(r1)
    assert "ALERTA: reduzir consumo" in r1["acoes"]

    print()
    print("=" * 60)
    print("CASO 2 — Previsão: vento=11")
    print("=" * 60)
    previsao = prever_energia_eolica({"vento": [8, 10, 12], "energia_eolica": [20, 25, 30]}, 11)
    print(f"Previsão de energia ≈ {previsao}")
    assert previsao == 27

    print()
    print("=" * 60)
    print("CASO 3 — Energia: geração=40, consumo=70")
    print("=" * 60)
    msg3 = analisar_energia(40, 70)
    print(msg3)
    assert msg3 == "ALERTA: consumo maior que geração"

    print()
    print("=" * 60)
    print("CASO 4 — Energia: geração=80, consumo=30")
    print("=" * 60)
    msg4 = analisar_energia(80, 30)
    print(msg4)
    assert msg4 == "SUGESTÃO: armazenar energia excedente"

    print()
    print("=" * 60)
    print("SIMULAÇÃO INTEGRADA")
    print("=" * 60)
    r_integrado = processar_colonia(
        energia=40,
        consumo=70,
        clima={"vento": 11, "temperatura_externa": -60},
        reserva=10,
        geracao=40,
    )
    exibir_resultado(r_integrado)

    print()
    print("Todos os casos de referência executados com sucesso.")


if __name__ == "__main__":
    executar_casos_referencia()
