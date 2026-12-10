# Simulations

## 1. Graphite / graphene — `src/graphite_honeycomb.py`

- **Lattice:** carbon atoms on a honeycomb lattice, two sublattices A and B, C–C distance a = 1.42 Å.
- **Bands:** nearest-neighbour tight binding, hopping t ≈ 2.8 eV. The π and π* bands touch at the Dirac points K and K′, so graphene is a zero-gap semimetal.
- **Why it matters here:** graphite's in-plane transport is governed by these bands; the out-of-plane direction is completely different. That anisotropy is the starting point of the dissertation experiment.

## 2. Hall effect — `src/hall_effect.py`

- **Single carrier:** V_H = I·B / (n·e·d). R_xy is linear in B; its sign identifies electrons vs holes.
- **Two bands:** with electrons and holes together, R_xy(B) bends and can change sign. In graphite a single-band Hall analysis fails — the curvature is the evidence for multiband transport.
- **Animation:** `src/hall_animation.py` shows the Lorentz force bending electron and hole trajectories in opposite senses.

## 3. Magnetotransport — `src/magnetotransport.py`

- **Device:** a graphite microstructure shaped like an "L", with two perpendicular arms A and B, measured in pulsed magnetic fields up to ~70 T (LNCMI/CNRS collaboration).
- **Result illustrated:** R_A/R_B ≈ 1.16 at low field; above ~20 T it deviates, reaching ~0.90 at 4 K near 55 T (normalised Γ ≈ 0.78); the effect weakens with temperature.
- **Data:** APPROXIMATE digitised readings from Table 4 of the dissertation — see `data/magnetotransport-approx.csv`. Not raw measured data.
