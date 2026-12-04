# fiber_specs.ipynb: design diagrams

Example of describing code with Mermaid. Each diagram answers a different question about the same small notebook (cell 1, the ipywidgets version).

## 1. Data flow: where do the values come from and go?

A **flowchart** is the most useful diagram for design: boxes are data or steps, arrows are "feeds into".

```mermaid
%%{init: {"themeVariables": {"fontSize": "18px"}, "flowchart": {"wrappingWidth": 400}}}%%
flowchart TD
    defaults["fiber_config<br/>dict of defaults<br/>(core 11 um, clad 130 um,<br/>pump loss 1.65 dB/m)"]
    widgets["fiber_specs_widgets<br/>dict: name → FloatText"]
    grid["fiber_specs_grid<br/>GridBox, 3 columns"]
    ui["input_fiber_specs()<br/>returns VBox(grid)"]
    user(("User"))
    load["load_fiber_specs()<br/>returns [core, clad, loss]"]
    sim["Simulation code<br/>(main.ipynb)"]

    defaults -->|"one FloatText per entry"| widgets
    widgets -->|"children"| grid
    grid --> ui
    ui -->|"displayed in notebook"| user
    user -->|"edits values"| widgets
    widgets -->|"read .value"| load
    load --> sim
```

## 2. Structure: what objects exist and how are they related?

A **class diagram** shows the pieces and what each one holds. Useful when deciding how to organize code into functions or classes.

```mermaid
classDiagram
    class fiber_config {
        <<dict>>
        core_diameter_um = 11
        clad_diameter_um = 130
        pump_loss_db_per_m = 1.65
    }
    class fiber_specs_widgets {
        <<dict>>
        name to FloatText
    }
    class FloatText {
        float value
        str description
    }
    class fiber_specs_grid {
        <<GridBox>>
        3 columns of 250px
    }
    class functions {
        input_fiber_specs() VBox
        load_fiber_specs() list
    }

    fiber_config ..> fiber_specs_widgets : builds
    fiber_specs_widgets "1" *-- "3" FloatText : contains
    fiber_specs_grid o-- FloatText : lays out
    functions ..> fiber_specs_grid : displays
    functions ..> fiber_specs_widgets : reads values
```

## 3. Interaction over time: what happens when?

A **sequence diagram** shows the order of events between the user, the notebook, and other code. Useful for GUIs and anything with "first this, then that".

```mermaid
sequenceDiagram
    actor User
    participant NB as fiber_specs.ipynb
    participant W as FloatText widgets
    participant Main as main.ipynb

    Main->>NB: %run ./fiber_specs.ipynb
    NB->>W: create from fiber_config defaults
    Main->>NB: input_fiber_specs()
    NB-->>User: show 3-column input grid
    User->>W: type new core diameter
    Main->>NB: load_fiber_specs()
    NB->>W: read .value of each widget
    W-->>Main: [core, clad, loss]
```

## Using diagrams to design new code

Draw the diagram **before** writing code, then implement it box by box:

1. Start with the **flowchart**: list the inputs, the outputs, and the steps between them.
2. Turn each box into a variable or function, and each arrow into a function argument or return value.
3. Add a **sequence diagram** when timing matters, for example "the simulation runs when the user clicks Start".
4. Keep the diagram next to the code and update it when the design changes.
