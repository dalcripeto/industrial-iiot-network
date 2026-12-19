# Industrial IIoT Network

Secure remote supervision, edge computing and redundant telecommunications backbone in Cisco Packet Tracer.

## Network topology

![Cisco Packet Tracer topology showing the industrial fire alarm scenario](assets/topology.png)

[Open the Packet Tracer simulation](simulation/Industrial_IIoT_Network.pkt)

## Architecture
A home operator reaches the factory IoT server through a site-to-site IPsec VPN over simulated cellular access and a four-router optical OSPF ring (Brno, Ostrava, Poděbrady and Praha). The factory uses a C819 router, a 2960 switch, four VLANs, a local IoT server and an embedded fire-scenario controller.

## Experimental results
- 61 functional tests reported PASS; nine additional reliability scenarios evaluated.
- OSPF recovery: 24.04 s before and 6.02 s after timer optimization (75% reduction; one trial per configuration).
- VPN mean RTT: 56 ms; alternative path: 59 ms.
- 17/17 ping replies across four scenarios; small sample, not a reliability guarantee.
- Local automation survived WAN interruption, but the industrial router, switch, server and MCU remain critical dependencies.

## Documentation
- [Network design](documentation/network-design.md)
- [Embedded controller](documentation/embedded-system.md)
- [Security](documentation/security.md)
- [Performance](documentation/performance-evaluation.md)
- [Reliability](documentation/reliability-analysis.md)

## Scope
Educational simulation, not a certified fire protection system or production network. Results are author-reported. The Packet Tracer simulation is available below. Its embedded credentials have not been independently audited. Use only in an isolated lab. Public IP ranges are simulated, not assigned to this project.

## Visual results

![OSPF recovery comparison](assets/charts/ospf-recovery.svg)

![RTT comparison](assets/charts/rtt.svg)

## Project resources
- [Logical topology](documentation/architecture.md)
- [Original MCU source](firmware/industrial_controller.py)
- [Sanitized Cisco configurations](configurations/)
- [70 test cases](tests/test-cases.csv)
- [Raw RTT summary](tests/experimental-results.csv)
- [OSPF measurements](tests/ospf-recovery.csv)

## License
[MIT](LICENSE) applies to original project code and documentation, not Cisco software or third-party assets.
