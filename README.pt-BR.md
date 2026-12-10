# PhysicsSimulations

Simulações interativas de física — grafite, efeito Hall e magnetotransporte em campos magnéticos intensos — com notebooks e animações.

[Read in English](README.md)

## Simulações

| Simulação | O que mostra | Como rodar |
|---|---|---|
| Grafite / grafeno | Rede honeycomb (sub-redes A e B) e a estrutura de bandas tight-binding — as bandas se tocam no ponto de Dirac K | `python3 src/graphite_honeycomb.py` |
| Efeito Hall | Resistência Hall clássica (linear em B, sinal oposto para elétrons e buracos) e o efeito Hall de duas bandas — curvatura e troca de sinal, a assinatura do transporte multibanda no grafite | `python3 src/hall_effect.py` |
| Magnetotransporte | A razão entre as resistências dos braços R_A/R_B de um dispositivo de grafite em "L" vs campo magnético, a 4 K, 50 K e 150 K | `python3 src/magnetotransport.py` |
| Animação Hall | Elétrons e buracos curvando em sentidos opostos em campos E e B cruzados | `python3 src/hall_animation.py` |

## Figuras

### Rede honeycomb do grafeno

![Rede honeycomb do grafeno](img/graphite-honeycomb.png)

### Bandas tight-binding do grafeno

![Bandas tight-binding do grafeno](img/graphene-bands.png)

### Efeito Hall

![Efeito Hall](img/hall-effect.png)

### Efeito Hall de duas bandas

![Efeito Hall de duas bandas](img/hall-two-band.png)

### Magnetotransporte — R_A/R_B vs B

![Razão de magnetotransporte](img/magnetotransport-ratio.png)

### Animação do efeito Hall

![Animação do efeito Hall](img/hall-animation.gif)

## Como rodar

```bash
pip install -r requirements.txt
python3 src/graphite_honeycomb.py
python3 src/hall_effect.py
python3 src/magnetotransport.py
python3 src/hall_animation.py
```

Ou abra os notebooks em `notebooks/` — cada um espelha um script acima, com a física explicada passo a passo.

## Estrutura do repositório

```
PhysicsSimulations/
├── README.md
├── README.pt-BR.md
├── LICENSE
├── requirements.txt
├── data/
│   └── magnetotransport-approx.csv   # Curvas APROXIMADAS digitalizadas — não são dados medidos
├── docs/
│   └── simulations.md
├── img/
├── notebooks/
│   ├── 01-graphite-honeycomb.ipynb
│   ├── 02-hall-effect.ipynb
│   └── 03-magnetotransport.ipynb
└── src/
    ├── common/style.py
    ├── graphite_honeycomb.py
    ├── hall_effect.py
    ├── magnetotransport.py
    └── hall_animation.py
```

## Origem dos dados

As curvas de magnetotransporte em `data/magnetotransport-approx.csv` são **leituras aproximadas digitalizadas** da Tabela 4 da dissertação de mestrado do autor (*Uso de litografia eletrônica para criação de microestruturas e dispositivos*, FURG, 2026) — leitura gráfica, não dados medidos brutos. Elas ilustram o efeito para ensino e simulação. A reprodução exata precisa dos dados publicados do LNCMI. Não as apresente como dados medidos.

As figuras completas da dissertação e o código que as regenera estão em [Dissertacao-Edinaldo-Sa](https://github.com/EdinaldosaAcademy/Dissertacao-Edinaldo-Sa).

## Autor

Edinaldo Sá — Senior Software Engineer & Solution Architect, pesquisador de mestrado em física (Universidade de Varsóvia / FURG). https://www.edinaldosa.com.br/

## Licença

MIT — veja [LICENSE](LICENSE).
