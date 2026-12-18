# ARA 1606 · Gas Laws Simulator

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Squeeze it, heat it, watch the piston answer.

## What it does

Simulates Boyle's, Charles's and Gay-Lussac's laws plus PV = nRT, checking how close your state is to ideal. Ideal-gas model: real gases deviate at high pressure or low temperature.

Interface: piston pressure chamber · accent `#fb923c` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (deterministic, offline)

Input: `pressure_kpa=101.325`, `volume_l=24`, `temp_k=293.15`, `moles=1`

| | |
|---|---|
| Ideal pressure nRT/V (kPa) | 101.558 |
| Boyle: pressure at half volume (kPa) | 202.65 |
| Charles: volume at +50 K (L) | 28.0935 |
| Gay-Lussac: pressure at +50 K (kPa) | 118.607 |
| PV / nRT (1.00 = ideal match) | 0.9977 |

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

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

## Tests

`make check` runs the full test suite (including trilingual checks), regenerates the chart and diffs it, and runs the demo and the main command on the example.

## Privacy

Local and private: the server binds only to `127.0.0.1:16060`, no external network, no CDN, no telemetry, zero dependencies (standard library only).

## Honest limits

Educational simulator with the simplifications stated in the interface. It does not replace a teacher, laboratory manual or professional judgement. Ideal-gas model: real gases deviate at high pressure or low temperature.

## License

MIT © 2026 allyxzs
