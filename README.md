# Meshtastic DIY: ESP32-S3 N16R8 + EBYTE E22-900M22S

Repo para uso do Meshtastic com ESP32-S3 e E22.

Nó Meshtastic montado com:

- **ESP32-S3-DevKitC-1 N16R8** (clone com 2 portas USB-C e LED RGB; 16 MB de flash e 8 MB de PSRAM octal)
- **EBYTE E22-900M22S** (SX1262, 22 dBm, TCXO, alimentação de 1,8 a 3,7 V)
- **Antena TX915-FPC-4510** (868–930 MHz, 2 dBi, IPEX)

## Estrutura

```
meshtastic-s3-e22/
├── README.md                     ← este arquivo
├── esquematico.html              ← esquemático de ligação (abrir no navegador)
├── gerar_esquematico.py          ← gera o esquemático
├── variante/s3_devkitc_e22/      ← A PARTE QUE É DESTE PROJETO
│   ├── variant.h                 ← pinos da placa
│   └── platformio.ini            ← ambiente "s3-devkitc-e22"
├── build.ps1                     ← compila o firmware
├── upload.ps1                    ← grava o firmware no ESP32
├── monitor.ps1                   ← abre o log serial
├── comum.ps1                     ← preparação usada pelos 3 scripts acima
├── firmware/                     ← submódulo git: Meshtastic oficial, fixado na v2.7.26.54e0d8d (estável)
├── .venv/                        ← PlatformIO local (criado automaticamente, fora do git)
└── binarios/                     ← .bin gerados pelo build (fora do git)
```

O código do Meshtastic **não é modificado**. A variante fica em `variante/`, e os scripts
copiam essa pasta para `firmware/variants/esp32s3/diy/` antes de compilar.

### Clonar o projeto em outro computador
```powershell
git clone --recursive https://github.com/<usuario>/meshtastic-s3-e22.git meshtastic-s3-e22
cd meshtastic-s3-e22
.\build.ps1
```
Se clonou sem `--recursive`, não tem problema: o `build.ps1` baixa o submódulo e instala o PlatformIO sozinho.

Requisitos: Git e Python 3 instalados. Rode os scripts no **PowerShell**, não no Git Bash.

---

## 1. Material

| Item | Observação |
|---|---|
| ESP32-S3-DevKitC-1 N16R8 | |
| E22-900M22S | De preferência numa breakout de 2,54 mm |
| Antena 915 MHz IPEX | **Conecte antes de ligar.** Transmitir sem antena pode queimar o PA. |
| Capacitor de 100 µF (eletrolítico ou tântalo) | Entre VCC e GND, junto ao E22 |
| Capacitor de 100 nF (cerâmico) | Entre VCC e GND, junto ao E22 |
| Fios curtos (< 10 cm) | O SPI é sensível a fios longos |

---

## 2. Pinagem do E22-900M22S

| Pino | Função | Pino | Função |
|---|---|---|---|
| 1–5 | GND | 13 | DIO1 |
| 6 | RXEN | 14 | BUSY |
| 7 | TXEN | 15 | NRST |
| 8 | DIO2 | 16 | MISO |
| **9** | **VCC (3,3 V)** | 17 | MOSI |
| 10, 11, 12 | GND | 18 | SCK |
| | | 19 | NSS |
| 21 | ANT (sem uso, usamos o IPEX) | 20, 22 | GND |

> **Confira com o multímetro.** Os pinos GND têm continuidade com a blindagem metálica do módulo.
> Os pinos 6–9 e 13–19 **não** podem ter continuidade com a blindagem.

---

## 3. Ligação

Todos os fios vão para a **mesma fileira** do DevKit (a fileira que começa com 3V3).

| E22-900M22S | ESP32-S3 | Observação |
|---|---|---|
| 9 VCC | **3V3** | **Nunca no 5V** (o E22 aceita no máximo 3,7 V) |
| GND (1–5, 10–12, 20, 22) | **GND** | |
| 18 SCK | **GPIO 12** | |
| 16 MISO | **GPIO 13** | |
| 17 MOSI | **GPIO 11** | |
| 19 NSS | **GPIO 10** | |
| 15 NRST | **GPIO 9** | |
| 14 BUSY | **GPIO 8** | |
| 13 DIO1 | **GPIO 7** | |
| 6 RXEN | **GPIO 6** | |
| 7 TXEN | **Ponte com o pino 8 (DIO2)** | Solda direto no E22, sem ligação ao ESP32 |
| IPEX | Antena | |

```
 ESP32-S3 DevKitC-1 (fileira do 3V3)          E22-900M22S
 ┌──────────┐                                ┌──────────────┐
 │ 3V3   ●──┼────────────┬──[100µF]─┬─[100nF]┤ 9  VCC       │
 │ 3V3   ●  │            │          │        │              │
 │ RST   ●  │            └──────────┴──┐     │              │
 │ 4     ●  │                          │     │              │
 │ 5     ●  │                          │     │              │
 │ 6     ●──┼──────────────────────────┼─────┤ 6  RXEN      │
 │ 7     ●──┼──────────────────────────┼─────┤ 13 DIO1      │
 │ 15    ●  │                          │     │ 7  TXEN ─┐   │
 │ 16    ●  │                          │     │ 8  DIO2 ─┘ponte
 │ 17    ●  │ (OLED SDA, opcional)     │     │              │
 │ 18    ●  │ (OLED SCL, opcional)     │     │              │
 │ 8     ●──┼──────────────────────────┼─────┤ 14 BUSY      │
 │ 3     ●  │ não usar                 │     │              │
 │ 46    ●  │ não usar                 │     │              │
 │ 9     ●──┼──────────────────────────┼─────┤ 15 NRST      │
 │ 10    ●──┼──────────────────────────┼─────┤ 19 NSS       │
 │ 11    ●──┼──────────────────────────┼─────┤ 17 MOSI      │
 │ 12    ●──┼──────────────────────────┼─────┤ 18 SCK       │
 │ 13    ●──┼──────────────────────────┼─────┤ 16 MISO      │
 │ 14    ●  │                          │     │              │
 │ 5V    ●  │ NÃO LIGAR NO E22         │     │              │
 │ GND   ●──┼──────────────────────────┴─────┤ GND (todos)  │
 └──[COM][USB]                               └───[IPEX]─────┘
                                                    │
                                                 antena 915 MHz
```

GPIOs que **não** devem ser usados nesta placa:
- **0, 3, 45 e 46:** strapping, definem o modo de boot
- **19 e 20:** USB nativo
- **35, 36 e 37:** PSRAM octal do N16R8
- **43 e 44:** console serial

### Checklist antes de energizar
- [ ] Sem curto entre 3V3 e GND
- [ ] Nenhum fio no 5V
- [ ] Ponte entre os pinos 7 e 8 do E22 feita
- [ ] Capacitores soldados junto ao pino 9
- [ ] Antena conectada

---

## 4. Compilar e gravar

### Pré-requisito
Os scripts `.ps1` instalam o PlatformIO em `.venv\` (ambiente Python isolado) na primeira execução e usam essa instalação automaticamente.
As ferramentas do ESP32 ficam em `C:\pio`, um caminho curto que evita o limite de 260 caracteres do Windows.

Para usar a extensão **PlatformIO IDE** do VS Code (opção B) ou a linha de comando (opção C), rode o `build.ps1` uma vez antes: ele copia a variante para dentro do `firmware`.

### Opção A: scripts (PowerShell)
```powershell
cd C:\Users\rodri\meshtastic-s3-e22
.\build.ps1      # compila (a 1ª vez baixa o toolchain e demora)
.\upload.ps1 -Erase   # 1ª gravação: apaga a flash e grava (porta "COM")
.\upload.ps1          # gravações seguintes
.\monitor.ps1    # mostra o log serial
```

### Opção B: VS Code
1. Abra a pasta `firmware` no VS Code.
2. Na barra do PlatformIO, escolha o ambiente **`env:s3-devkitc-e22`**.
3. Clique em **Build** e depois em **Upload**.

### Opção C: linha de comando
```powershell
cd C:\Users\rodri\meshtastic-s3-e22\firmware
pio run -e s3-devkitc-e22                    # compila
pio run -e s3-devkitc-e22 -t erase           # apaga a flash (1ª vez)
pio run -e s3-devkitc-e22 -t upload          # grava
pio device monitor -b 115200                 # log
```

**Dicas:**
- Use a porta USB-C marcada **COM** para gravar e para ver o log.
- Se o upload não conectar: segure **BOOT**, aperte **RST** e solte o BOOT.
- Na primeira gravação, faça o **erase** da flash.

---

## 5. Configuração inicial (app Meshtastic)

1. Conecte por Bluetooth (app Android/iOS) ou via USB em https://client.meshtastic.org
2. **LoRa → Região:** `ANZ` (915–928 MHz, permitido no Brasil). Se a sua versão tiver uma região específica para o Brasil, prefira essa.
3. **Preset:** `LONG_FAST` (padrão da malha pública)
4. **Potência:** até 22 dBm. A antena tem 2 dBi, o que dá ~24 dBm de EIRP.
5. Defina o nome do nó (longo e curto).

---

## 6. Diagnóstico

| Sintoma no log / comportamento | Causa provável |
|---|---|
| `SX1262 init success` | Tudo certo |
| `init failed` com código `-2` (chip não encontrado) | Fiação SPI (SCK/MISO/MOSI/NSS), GND ou alimentação |
| Timeout / travado em BUSY | Pino BUSY (GPIO 8) ou NRST (GPIO 9) |
| Erro de TCXO / calibração | Alimentação instável. Confira os capacitores. |
| Init ok, mas não recebe nem envia | Falta a ponte TXEN↔DIO2, o RXEN (GPIO 6) está errado ou a antena não está conectada |
| Reinicia ao transmitir | Queda de tensão. Faltam os capacitores ou o cabo/fonte USB é fraco. |
| Alcance muito curto | Antena mal posicionada. Deixe a FPC longe do ESP32 e de cabos, na vertical. |

---

## 7. Opcionais

Edite `variante/s3_devkitc_e22/variant.h`. Não edite a cópia dentro de `firmware/`: ela é sobrescrita a cada build.

- **OLED SSD1306:** SDA → GPIO 17, SCL → GPIO 18. Remova a linha `HAS_SCREEN 0`. O I2C já fica fixo nesses pinos.
- **GPS:** TX do GPS → GPIO 15, RX do GPS → GPIO 16. Troque para `HAS_GPS 1` e descomente os pinos.
- **LED RGB da placa:** descomente o bloco `NEOPIXEL` (GPIO 48; em alguns clones é o 38).

## 8. Atualizar o firmware

```powershell
cd C:\Users\rodri\meshtastic-s3-e22\firmware
git fetch --depth 1 origin tag <nova-tag>
git checkout <nova-tag>
git submodule update --init
cd ..
.\build.ps1
git add firmware
git commit -m "Atualiza Meshtastic para <nova-tag>"
```
A variante fica em `variante/` e não é afetada pela atualização. Se a compilação falhar depois de atualizar, compare com as variantes oficiais em `firmware/variants/esp32s3/diy/`: os nomes dos defines às vezes mudam entre versões.

## Referências
- Firmware Meshtastic: https://github.com/meshtastic/firmware
- Manual EBYTE E22-900M22S: https://manuals.online/ebyte/wireless-module/e22-900m22s/user-manual/14ccs
- Discussão sobre módulos E22 no Meshtastic: https://github.com/meshtastic/firmware/discussions/3948

## Licença
GPL-3.0, a mesma do Meshtastic. Veja [LICENSE](LICENSE).
