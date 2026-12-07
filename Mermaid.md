---
config:
  layout: fixed
---
flowchart TB
 subgraph s1["Untitled subgraph"]
        n1["Rectangle"]
        n2(["Stadium"])
  end
    A["Christmas"] -- Get money --> B("Go shopping")
    B --> C{"Let me think"}
    C -- One --> D["Laptop"]
    C -- Two --> E["iPhone"]
    C -- Three --> F["fa:fa-car Car"]

    n1@{ shape: rect}