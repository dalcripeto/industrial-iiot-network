# Architecture

```mermaid
flowchart LR
 Home[Home operator] --> H[C819 Home]
 H --> B[Brno]
 B --- O[Ostrava]
 O --- P[Poděbrady]
 P --- R[Praha]
 R --- B
 P --- Broker[Original broker]
 R --> F[C819 Factory]
 F --> S[2960 switch]
 S --> M[Management VLAN 10]
 S --> C[Controller VLAN 20]
 S --> A[Actuator VLAN 30]
 S --> E[Edge server VLAN 40]
 C --> MCU[MCU]
 MCU --> L[Local alarm and door command]
 E -. IoT rules .-> A
```

Logical diagram: cellular access and central offices are abstracted. The IPsec tunnel terminates on the two C819 routers; local automation uses the factory server rather than the original WAN broker.
