#!/usr/bin/env python3
# Simulador: custo de UM ciclo de clock desperdicado numa Big Tech
# Formula do tiozao: ciclo x joules/ciclo x pacotes x maquinas = conta de luz
# Rodar: python3 simulador_ciclo.py

def simular(nome, servidores, cores, ghz, watts_core, pue, preco_kwh_usd,
            ciclos_desperdicados_por_pacote=1, pacotes_por_segundo_por_servidor=1_000_000):
    joules_por_ciclo = watts_core / (ghz * 1e9)
    ciclos_ano = (ciclos_desperdicados_por_pacote
                  * pacotes_por_segundo_por_servidor
                  * servidores * 86400 * 365)
    kwh_ano = ciclos_ano * joules_por_ciclo / 3.6e6 * pue
    usd_ano = kwh_ano * preco_kwh_usd
    unidade = "ciclo desperdicado" if ciclos_desperdicados_por_pacote == 1 else "ciclos desperdicados"
    print(f"{nome}:")
    print(f"  {servidores:,} servidores x {cores} cores @ {ghz} GHz, {watts_core} W/core, PUE {pue}")
    print(f"  {ciclos_desperdicados_por_pacote:,} {unidade}/pacote a {pacotes_por_segundo_por_servidor:,} pacotes/s/servidor")
    print(f"  = {ciclos_ano:.2e} ciclos/ano = {kwh_ano:,.0f} kWh/ano = US$ {usd_ano:,.0f}/ano")
    print()
    return usd_ano

if __name__ == "__main__":
    PRECO_EIA_2026 = 0.0916  # media industrial EUA, EIA out/2026
    print("=== UM ciclo desperdicado por pacote ===")
    simular("Data center medio", 10_000, 32, 3.0, 15, 1.2, PRECO_EIA_2026)
    simular("Big Tech (100 mil servidores)", 100_000, 32, 3.0, 15, 1.2, PRECO_EIA_2026)
    simular("Meta escala (~1 milhao de servidores, estimativa)", 1_000_000, 32, 3.0, 15, 1.2, PRECO_EIA_2026)
    print("=== O medido em 26/12/2026: 21.708 ciclos economizados por pacote (TCP/IP x Q64P) ===")
    simular("Big Tech com o desperdicio medido", 100_000, 32, 3.0, 15, 1.2, PRECO_EIA_2026,
            ciclos_desperdicados_por_pacote=21708)
