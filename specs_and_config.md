# Fiber specs and simulation config: data flow

Data flow through the Solara GUI: `fiber_specs_solara.py`, `sim_config_solara.py`, and `app.py`, which combines them.

## 1. fiber_specs_solara.py

```mermaid
%%{init: {"themeVariables": {"fontSize": "18px"}, "flowchart": {"wrappingWidth": 400}}}%%
flowchart TD
    defaults["FIBER_SPECS_DEFAULTS<br/>core 11 um, clad 130 um,<br/>pump loss 1.65 dB/m"]
    state["fiber_specs<br/>dict: name → solara.reactive"]
    panel["FiberSpecsPanel()<br/>Card with 3-column grid<br/>of InputFloat"]
    user(("User"))
    reset["reset_to_defaults()"]
    load["load_fiber_specs()<br/>returns [core, clad, loss]"]
    shown["Values line<br/>shown in the panel"]
    bug["display(FiberSpecsPanel())<br/>at end of file:<br/>notebook-only, breaks app.py"]

    defaults -->|"float() of each"| state
    state -->|"bound to inputs"| panel
    panel -->|"shows inputs"| user
    user -->|"types value + Enter"| state
    user -->|"Reset button"| reset
    defaults --> reset
    reset -->|"sets each value"| state
    state -->|".value"| load
    load --> shown

    classDef problem fill:#fde2e2,stroke:#b91c1c,color:#7f1d1d
    class bug problem
```

## 2. sim_config_solara.py

Same pattern as fiber specs, plus a pumping selector.

```mermaid
%%{init: {"themeVariables": {"fontSize": "18px"}, "flowchart": {"wrappingWidth": 400}}}%%
flowchart TD
    defaults["SIM_CONFIG_DEFAULTS<br/>9 values: pump powers and<br/>wavelengths, signal, fiber length,<br/>integration steps, passes"]
    options["PUMPING_OPTIONS<br/>Cladding-Pumped, Core-Pumped"]
    state["sim_config<br/>dict: name → solara.reactive"]
    pumping["pumping<br/>solara.reactive"]
    panel["SimConfigPanel()<br/>Card with Pumping select<br/>and 2-column grid of InputFloat"]
    user(("User"))
    reset["reset_to_defaults()"]
    load["load_sim_config()<br/>returns list of 9 values"]
    shown["Pumping + Values line<br/>shown in the panel"]

    defaults -->|"float() of each"| state
    options -->|"first option"| pumping
    options -->|"select choices"| panel
    state -->|"bound to inputs"| panel
    pumping -->|"bound to select"| panel
    panel -->|"shows inputs"| user
    user -->|"types value + Enter"| state
    user -->|"picks pumping"| pumping
    user -->|"Reset button"| reset
    defaults --> reset
    reset -->|"sets each value"| state
    state -->|".value"| load
    load --> shown
    pumping --> shown
```

Note: Reset restores the 9 numeric values but not the pumping choice.

## 3. app.py: both panels on one page

```mermaid
%%{init: {"themeVariables": {"fontSize": "18px"}, "flowchart": {"wrappingWidth": 400}}}%%
flowchart TD
    run["uv run solara run app.py"]
    page["Page()<br/>title: Yb Fiber Amplifier"]
    column["solara.Column"]
    fsmod["fiber_specs_solara.py"]
    scmod["sim_config_solara.py"]
    fs["FiberSpecsPanel()"]
    sc["SimConfigPanel()"]
    browser(("Browser"))
    future["Simulation code<br/>(not written yet)"]

    run --> page
    fsmod -->|"import"| fs
    scmod -->|"import"| sc
    page --> column
    column -->|"top"| fs
    column -->|"below"| sc
    fs --> browser
    sc --> browser
    fs -.->|"load_fiber_specs()"| future
    sc -.->|"load_sim_config(), pumping"| future
```

Dashed arrows show where a future simulation step would read the inputs. Both panels run in the same Python process, so the simulation code can call `load_fiber_specs()` and `load_sim_config()` directly.

## Known issues

- **`app.py` crashes on start** with `NameError: name 'display' is not defined`, raised by the last line of `fiber_specs_solara.py`. `display()` only exists inside a notebook. Removing that line fixes it.
- **Running a panel file on its own needs the component name.** Neither panel file defines `Page()`, which Solara looks for by default. Name the panel instead: `uv run solara run sim_config_solara.py:SimConfigPanel` (and `fiber_specs_solara.py:FiberSpecsPanel`, once the `display()` line is removed).
- **Each panel sets the page title** (`solara.Title`), so in `app.py` the panel titles compete with "Yb Fiber Amplifier". Removing `solara.Title` from the panels leaves the title to `app.py`.
