# ARA 1606 · Simulador de Leyes de los Gases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Comprime, calienta y mira responder el pistón.

## Qué hace

Simula las leyes de Boyle, Charles y Gay-Lussac y PV = nRT, comprobando qué tan cerca está el estado del ideal. Modelo de gas ideal: los gases reales se desvían a alta presión o baja temperatura.

Interface: piston pressure chamber · accent `#fb923c` · Python · trilingual EN/PT/ES (English default, selector + saved preference).

## Demo (determinista, sin conexión)

Input: `pressure_kpa=101.325`, `volume_l=24`, `temp_k=293.15`, `moles=1`

| | |
|---|---|
| Presión ideal nRT/V (kPa) | 101.558 |
| Boyle: presión con la mitad del volumen (kPa) | 202.65 |
| Charles: volumen a +50 K (L) | 28.0935 |
| Gay-Lussac: presión a +50 K (kPa) | 118.607 |
| PV / nRT (1,00 = ideal) | 0.9977 |

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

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

## Pruebas

`make check` ejecuta la suite completa (incluidas comprobaciones trilingües), regenera el gráfico y lo compara, y ejecuta la demo y el comando principal con el ejemplo.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:16060`, sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar).

## Límites honestos

Simulador educativo con las simplificaciones declaradas en la interfaz. No sustituye a un docente, un manual de laboratorio ni el juicio profesional. Modelo de gas ideal: los gases reales se desvían a alta presión o baja temperatura.

## Licencia

MIT © 2026 allyxzs
