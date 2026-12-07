"""Fiber specification inputs: Solara version of fiber_specs.ipynb.

Run with:
    uv run solara run fiber_specs_solara.py
"""

import solara

# Default values. Order matters: load_fiber_specs() returns values in this order.
FIBER_SPECS_DEFAULTS = {
    "Core Diameter (um)": 11,
    "Clad Diameter (um)": 130,
    "Pump Loss (db/m)": 1.65,
}

fiber_specs = {
    name: solara.reactive(float(val)) for name, val in FIBER_SPECS_DEFAULTS.items()
}


def load_fiber_specs():
    """Return the current values as a list, in FIBER_SPECS_DEFAULTS order."""
    return [r.value for r in fiber_specs.values()]


def reset_to_defaults():
    for name, val in FIBER_SPECS_DEFAULTS.items():
        fiber_specs[name].set(float(val))


@solara.component
def FiberSpecsPanel():
    solara.Title("Fiber Specifications")
    with solara.Card("Fiber Specifications", style={"max-width": "800px"}):
        with solara.GridFixed(columns=3, align_items="end"):
            for name, r in fiber_specs.items():
                solara.InputFloat(name, value=r, continuous_update=False)
        solara.Button("Reset to defaults", on_click=reset_to_defaults)
        solara.Markdown(f"**Values:** {load_fiber_specs()}")
# display(FiberSpecsPanel())