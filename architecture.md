# Yb-Doped Fiber Amplifier Simulation — Architecture

Scope: CW / steady-state, two-level Yb rate equations, spectrally resolved forward + backward ASE, co-/counter-/bidirectional pumping, double-clad (cladding) pumping.

Outputs: power vs. length, inversion vs. length, output spectrum, parameter sweeps.

## System overview

```mermaid
flowchart TD
  subgraph IN["1. Inputs (config file / dataclasses)"]
    FIB["FiberParams<br/>length L, core/clad radius, NA<br/>Yb concentration N_t, background loss"]
    SPEC["Spectroscopy<br/>sigma_a(λ), sigma_e(λ), tau"]
    PUMP["PumpConfig<br/>λ_p, P_fwd, P_bwd"]
    SIG["SignalConfig<br/>λ_s, P_s_in"]
    GRID["ASE / numerics<br/>wavelength grid, z steps, tolerance"]
  end

  subgraph SETUP["2. Channel setup"]
    OVL["Overlap factors<br/>Γ_s (core mode)<br/>Γ_p = A_core / A_clad"]
    CH["Channel list<br/>pump+, pump−, signal+, ASE+ bins, ASE− bins<br/>each: λ, direction, Γ, sigma_a, sigma_e"]
  end

  subgraph MODEL["3. Physics model"]
    RATE["Steady-state rate equation<br/>n2(z) from all channel powers"]
    PROP["Propagation equations<br/>dP/dz = ±[gain − absorption − loss]·P<br/>+ spontaneous ASE term"]
  end

  subgraph SOLVE["4. Boundary-value solver"]
    GUESS["Initial guess for backward channels"]
    FWD["Integrate forward channels<br/>z = 0 → L"]
    BWD["Integrate backward channels<br/>z = L → 0"]
    CONV{"Converged?"}
  end

  subgraph OUT["5. Results and post-processing"]
    RES["SimulationResult<br/>z, P_k(z), n2(z)"]
    POST["Derived quantities<br/>gain, output spectrum, efficiency, ASE power"]
    PLOT["Plots and export<br/>P vs z, n2 vs z, spectrum"]
  end

  SWEEP["6. Sweep runner<br/>loops over L, pump power, ..."]

  FIB --> OVL
  PUMP --> CH
  SIG --> CH
  GRID --> CH
  SPEC --> CH
  OVL --> CH
  CH --> GUESS
  GUESS --> FWD
  FWD --> BWD
  BWD --> CONV
  CONV -- no --> FWD
  CONV -- yes --> RES
  FWD -. uses .-> PROP
  BWD -. uses .-> PROP
  PROP -. needs n2 .-> RATE
  RES --> POST
  POST --> PLOT
  SWEEP -. builds configs .-> IN
  RES -. collected by .-> SWEEP
```

## Open design decisions

- **Solver method:** forward/backward iteration (shown above) vs. `scipy.integrate.solve_bvp`.
- **Data layout:** one power array of shape (channels × z) vs. one object per channel.
- **Cross-section data:** loaded from CSV files vs. a built-in fitted model.
