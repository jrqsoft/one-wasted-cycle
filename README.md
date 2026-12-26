# The Cost of One Wasted Clock Cycle

> **[Live Interactive Simulator](https://jrqsoft.github.io/one-wasted-cycle/)** · **[Ler em Português (`README_ptBR.md`)](./README_ptBR.md)**

**One wasted cycle x joules per cycle x packets x machines = the electricity bill.**

Nobody does this simple account. This simulator does it in the open,
with every assumption printed, so anyone can check it — and change
the numbers to their own machines.

## The formula

```
joules_per_cycle = watts_per_core / (GHz x 1e9)
cycles_per_year  = wasted_cycles_per_packet x packets/s/server
                   x servers x 86,400 x 365
kWh_per_year     = cycles_per_year x joules_per_cycle / 3.6e6 x PUE
USD_per_year     = kWh_per_year x price_per_kWh
```

## Measured, not invented (2026-12-26, 1 core, 512-byte packets)

| Path | Packets/s | Useful Gbps | CPU per 1M packets |
|---|---|---|---|
| TCP/IP full stack | 137,072 | 0.56 | 7.243 s |
| Q64P edge decision | 173,800,000 | 711.9 equiv. | 0.007 s |

Saved per packet: **21,708 cycles**. TCP/IP burns **1,034x** the CPU
of Q64P for the same million packets. Honest caveat: Q64P measured
in an in-memory ring (XDP-style edge decision, no physical NIC);
TCP/IP measured over loopback with real syscalls. The comparison is
the cost of the stack.

## Run it

```
python3 simulador_ciclo.py
```

Edit the machine parameters at the bottom — servers, cores, GHz,
watts per core, PUE, price — and the account is yours.

JRQ Soft. Bare metal, roots. Measure, don't invent.

## Sources (public data)

- Electricity price default US$ 0.0916/kWh: EIA industrial average, Oct 2026.
- PUE default 1.2 is conservative: industry average 1.56 (Uptime Institute
  2024); Google fleet 1.09, Meta ~1.08.
- 100,000 servers is an example, not a claim: Meta alone is publicly
  estimated at 1-2 million servers. Use your own fleet size.
- 21,708 wasted cycles/packet measured 2026-12-26; bench in github.com/jrqsoft/Q64P.
