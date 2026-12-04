"""Simulation configuration inputs: Solara version of sim_config.ipynb.

Run with:
    uv run solara run sim_config_solara.py
"""

import solara

PUMPING_OPTIONS = ["Cladding-Pumped", "Core-Pumped"]

# Default values. Order matters: load_sim_config() returns values in this order.
SIM_CONFIG_DEFAULTS = {
    "Forward Pump Power (W)": 4.0,
    "Forward Pump Wavelength (nm)": 976,
    "Backward Pump Power (W)": 1.65,
    "Backward Pump Wavelength (nm)": 976,
    "Signal Input (mW)": 0.01,
    "Signal Wavelength (nm)": 1053,
    "Fiber Length (m)": 4.0,
    "Number of Integration Steps": 100,
    "Number of Forward and Backward Passes": 4,
}

pumping = solara.reactive(PUMPING_OPTIONS[0])
sim_config = {
    name: solara.reactive(float(val)) for name, val in SIM_CONFIG_DEFAULTS.items()
}


def load_sim_config():
    """Return the current values as a list, in SIM_CONFIG_DEFAULTS order."""
    return [r.value for r in sim_config.values()]


def reset_to_defaults():
    for name, val in SIM_CONFIG_DEFAULTS.items():
        sim_config[name].set(float(val))


@solara.component
def SimConfigPanel():
    solara.Title("Simulation Configuration")
    with solara.Card("Simulation Configuration", style={"max-width": "650px"}):
        solara.Select(
            label="Pumping",
            values=PUMPING_OPTIONS,
            value=pumping,
            style={"max-width": "200px"},
        )
        with solara.GridFixed(columns=2, align_items="end"):
            for name, r in sim_config.items():
                solara.InputFloat(name, value=r, continuous_update=False)
        solara.Button("Reset to defaults", on_click=reset_to_defaults)
        solara.Markdown(f"**Pumping:** {pumping.value}  \n**Values:** {load_sim_config()}")
