# O custo de um ciclo de clock desperdiçado

> **[Abrir Simulador Interativo ao Vivo](https://jrqsoft.github.io/one-wasted-cycle/)** · **[Read in English (`README.md`)](./README.md)**

**Um ciclo desperdiçado x joules por ciclo x pacotes x máquinas = a conta de luz.**

Ninguém faz essa conta simples. Este simulador faz na frente de todo
mundo, com cada premissa impressa, pra qualquer um conferir — e
trocar os números pelas próprias máquinas.

## A fórmula

```
joules_por_ciclo = watts_por_core / (GHz x 1e9)
ciclos_por_ano   = ciclos_desperdicados_por_pacote x pacotes/s/servidor
                   x servidores x 86.400 x 365
kWh_por_ano      = ciclos_por_ano x joules_por_ciclo / 3,6e6 x PUE
USD_por_ano      = kWh_por_ano x preco_do_kWh
```

## Medido, não inventado (26/12/2026, 1 core, pacotes de 512 bytes)

| Caminho | Pacotes/s | Gbps úteis | CPU por 1 milhão de pacotes |
|---|---|---|---|
| TCP/IP pilha completa | 137.072 | 0,56 | 7,243 s |
| Q64P decisão na borda | 173.800.000 | 711,9 equiv. | 0,007 s |

Economia por pacote: **21.708 ciclos**. O TCP/IP queima **1.034x**
a CPU do Q64P pro mesmo milhão de pacotes. Ressalva honesta: Q64P
medido em anel em memória (decisão na borda estilo XDP, sem NIC
física); TCP/IP medido em loopback com syscall real. A comparação
é o custo da pilha.

## Rodar

```
python3 simulador_ciclo.py
```

Edite os parâmetros da máquina no final — servidores, cores, GHz,
watts por core, PUE, preço — e a conta é sua.

JRQ Soft. Bare metal, raízes. Medir, não inventar.

## Fontes (dados públicos)

- Preço padrão da eletricidade US$ 0,0916/kWh: EIA (US Energy Information Administration), média industrial, out/2026 (`eia.gov/electricity/monthly`).
- PUE padrão 1,2 é conservador: a média da indústria é 1,56 (Uptime Institute 2024); frota Google 1,09, Meta ~1,08.
- 100.000 servidores é um exemplo, não uma afirmação: a Meta sozinha é estimada publicamente em 1–2 milhões de servidores; o Gartner estima ~80 milhões de servidores instalados no mundo. Coloque o tamanho da sua própria frota.
- 21.708 ciclos desperdiçados/pacote medidos em 26/12/2026; benchmarks em [github.com/jrqsoft/Q64P](https://github.com/jrqsoft/Q64P).
