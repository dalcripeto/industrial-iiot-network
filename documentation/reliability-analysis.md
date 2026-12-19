# Reliability analysis

| Test | Failure | Reported outcome | Observation |
|---|---|---|---|
|62|Factory router|DEGRADED|Local alarm works; inter-VLAN routing lost|
|63|Switch|FAIL|Network communication lost; local alarm works|
|64|Edge server|FAIL|Networked actuators unavailable|
|65|MCU|FAIL|Controller-dependent functions fail|
|66|Temperature sensor|DEGRADED|Incorrect interpretation|
|67|Smoke sensor|RESILIENT (partial)|Temperature channel still triggers alarm|
|68|MCU restart|RESILIENT (reported)|Persistence unverified; firmware initializes latch false|
|69|Server recovery|RESILIENT|No detailed observations supplied|
|70|Full recovery|RESILIENT|No detailed observations supplied|

Four reported resilient, two degraded, three failed. These counts do not estimate availability. WAN-independent automation was demonstrated separately. Router, switch, server and MCU are single points of failure for dependent services. Future work: sensor diagnostics, persistent state, independent certified safety control, infrastructure redundancy and health monitoring. Not a certified fire safety system.
