# PhysicsSimulations

Interactive physics simulations — graphite, the Hall effect, and magnetotransport in high magnetic fields — with notebooks and animations.

[Leia em português](README.pt-BR.md)

## Simulations

| Simulation | What it shows | Run it |
|---|---|---|
| Graphite / graphene | Honeycomb lattice (sublattices A and B) and the tight-binding band structure — the bands touch at the Dirac point K | `python3 src/graphite_honeycomb.py` |
| Hall effect | Classical Hall resistance (linear in B, opposite sign for electrons and holes) and the two-band Hall effect — curvature and sign change, the fingerprint of multiband transport in graphite | `python3 src/hall_effect.py` |
| Magnetotransport | The arm resistance ratio R_A/R_B of a graphite "L" device vs magnetic field, at 4 K, 50 K and 150 K | `python3 src/magnetotransport.py` |
| Hall animation | Electrons and holes curving in opposite senses in crossed E and B fields | `python3 src/hall_animation.py` |

## Figures

### Graphene honeycomb lattice

![Graphene honeycomb lattice](img/graphite-honeycomb.png)

### Graphene tight-binding bands

![Graphene tight-binding bands](img/graphene-bands.png)

### Hall effect

![Hall effect](img/hall-effect.png)

### Two-band Hall effect

![Two-band Hall effect](img/hall-two-band.png)

### Magnetotransport — R_A/R_B vs B

![Magnetotransport ratio](img/magnetotransport-ratio.png)

### Hall animation

![Hall animation](img/hall-animation.gif)

## Run

```bash
pip install -r requirements.txt
python3 src/graphite_honeycomb.py
python3 src/hall_effect.py
python3 src/magnetotransport.py
python3 src/hall_animation.py
```

Or open the notebooks in `notebooks/` — each one mirrors a script above, with the physics explained step by step.

## Repository layout

```
PhysicsSimulations/
├── README.md
├── README.pt-BR.md
├── LICENSE
├── requirements.txt
├── data/
│   └── magnetotransport-approx.csv   # APPROXIMATE digitised curves — not measured data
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

## Data provenance

The magnetotransport curves in `data/magnetotransport-approx.csv` are **approximate digitised readings** from Table 4 of the author's master's dissertation (*Uso de litografia eletrônica para criação de microestruturas e dispositivos*, FURG, 2026) — a graphical reading, not raw measured data. They illustrate the effect for teaching and simulation. Exact reproduction needs the published LNCMI data. Do not present them as measured data.

The full dissertation figures and their regeneration code live in [Dissertacao-Edinaldo-Sa](https://github.com/EdinaldosaAcademy/Dissertacao-Edinaldo-Sa).

## Author

Edinaldo Sá — Senior Software Engineer & Solution Architect, physics master's researcher (University of Warsaw / FURG). https://www.edinaldosa.com.br/

## License

MIT — see [LICENSE](LICENSE).
