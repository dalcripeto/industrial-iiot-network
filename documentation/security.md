# Security

Site-to-site IKEv1/IPsec tunnel: home peer 148.23.0.1, factory peer 82.12.0.2 (negotiated cellular addresses observed in tests). AES-256, pre-shared authentication, DH group 5, ESP AES-256/SHA HMAC. Protected selectors: home 192.168.0.0/24 to factory server 10.10.40.250/32 and reverse. NAT exemption precedes general overload permits.

Inbound controller and actuator ACLs block direct traffic between VLANs 20 and 30, permitting other traffic. This is not a comprehensive least-privilege firewall. SSH v2 and management subnet VTY access restrictions on industrial router and switch. Sticky port security, restrict violation mode and BPDU guard on sprinkler ports. Unused FastEthernet ports disabled.

Legacy IKEv1/DH5/SHA1, HTTP dashboard and static peer assumptions are simulator limitations. Production designs require modern authentication, encryption, explicit firewall policy and credential management. No original passwords, hashes or VPN secrets are published. Original binary withheld pending review.
