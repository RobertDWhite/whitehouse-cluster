# Default-deny ingress

The first policy blocks all inbound traffic in the namespace. The second lets only the gateway reach the app port.

This covers ingress only. Add an egress policy, including DNS, for workloads that should not reach the internet.
