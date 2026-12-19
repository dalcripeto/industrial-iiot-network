# Network design

| VLAN | Purpose | Subnet | Gateway |
|---|---|---|---|
|10|Management|10.10.10.0/24|10.10.10.1|
|20|Controllers|10.10.20.0/24|10.10.20.1|
|30|Actuators|10.10.30.0/24|10.10.30.1|
|40|Servers|10.10.40.0/24|10.10.40.1|
|999|Native/unused|None|None|

Edge server: 10.10.40.250; switch management: 10.10.10.2. C819 Gi0 subinterfaces provide router-on-a-stick routing and DHCP. Switch Gi0/1 trunks VLANs 10,20,30,40,999; Fa0/1 management, Fa0/2 controller AP, Fa0/3–5 sprinklers, Fa0/6 actuator AP, Fa0/7 server. Fa0/8–24 shut down.

## Backbone
| Link | Subnet | Endpoints |
|---|---|---|
|Brno–Praha|1.1.1.0/30|.1/.2|
|Brno–Ostrava|1.1.1.4/30|.5/.6|
|Praha–Poděbrady|1.1.1.8/30|.9/.10|
|Ostrava–Poděbrady|1.1.1.12/30|.13/.14|

OSPF process 1 area 0; ring interfaces Hello 1 s, Dead 4 s. Brno static route 148.23.0.0/16 via 20.20.20.2; Praha static route 82.12.0.0/16 via 20.20.20.6; redistributed into OSPF. Broker segment 8.8.8.0/24 at Poděbrady. Home LAN 192.168.0.0/24. All public addresses are simulation-only.
