# ARA 1606 · Simulador das Leis dos Gases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Aperte, aqueça e veja o pistão responder.

## O que faz

Simula as leis de Boyle, Charles e Gay-Lussac e PV = nRT, conferindo quão perto o estado está do ideal. Modelo de gás ideal: gases reais desviam em alta pressão ou baixa temperatura.

Interface: piston pressure chamber · accent `#fb923c` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (determinística, offline)

Input: `pressure_kpa=101.325`, `volume_l=24`, `temp_k=293.15`, `moles=1`

| | |
|---|---|
| Pressão ideal nRT/V (kPa) | 101.558 |
| Boyle: pressão com metade do volume (kPa) | 202.65 |
| Charles: volume a +50 K (L) | 28.0935 |
| Gay-Lussac: pressão a +50 K (kPa) | 118.607 |
| PV / nRT (1,00 = ideal) | 0.9977 |

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1606 demo
./bin/ara1606 simulate exemplo/entrada.json
./bin/ara1606 grafico assets/grafico.svg
./bin/ara1606 serve   # http://127.0.0.1:16060
./bin/ara1606 --version
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1606","porta":16060}`
- `GET /api/demo`
- `POST /api/simulate` with a JSON body like `exemplo/entrada.json`

## Testes

`make check` roda a suíte completa (incluindo checagens trilíngues), regenera o gráfico e faz diff, e roda a demo e o comando principal no exemplo.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:16060`, sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão).

## Limites honestos

Simulador educacional com as simplificações declaradas na interface. Não substitui professor, roteiro de laboratório nem julgamento profissional. Modelo de gás ideal: gases reais desviam em alta pressão ou baixa temperatura.

## Licença

MIT © 2026 allyxzs
