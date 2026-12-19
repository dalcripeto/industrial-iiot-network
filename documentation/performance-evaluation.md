# Performance evaluation

| Scenario | Min RTT ms | Mean RTT ms | Max RTT ms | Sent | Received |
|---|---:|---:|---:|---:|---:|
|LAN|0|Unverified|1|4|4|
|WAN|28|46|69|5|5|
|VPN|26|56|110|4|4|
|Alternative path|43|59|86|4|4|

LAN mean reported as 4 ms contradicts maximum 1 ms; excluded from latency comparison. All 17 packets received. Different endpoints prevent isolating VPN overhead. Individual RTT samples unavailable; jitter not calculated.

OSPF recovery before 24.04 s, after 6.02 s: 75% reduction, 4x speedup. Hello/Dead changed from assumed default 10/40 s to verified configuration 1/4 s. One trial each; exact recovery endpoint not confirmed. Repeat trials and larger packet samples required. Simulator results are not physical network guarantees.
