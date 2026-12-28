# whitehouse-cluster

## (AI Summary)

This is the public companion to a self-hosted [RKE2](https://docs.rke2.io/) Kubernetes cluster managed through [Argo CD](https://argo-cd.readthedocs.io/). It brings local AI inference and transcription, communications, media libraries, home automation, and research applications together on a shared platform. The live configuration is kept in a private repository; this one holds the overview and cleaned-up examples you can reuse.

Hybrid post-quantum cryptography (PQC) protects selected connections and encrypted files. The scope varies by service: a tunnel can require post-quantum key exchange, a DNS client can negotiate it, and a backup job can encrypt an archive for a hybrid recipient.

*Reviewed December 13, 2026. This overview describes the architecture and selected workloads. It omits private endpoints, host assignments, access procedures, and operational status.*

## Post-quantum cryptography

Hybrid key exchange combines a classical algorithm with a post-quantum algorithm. For example, `X25519MLKEM768` combines X25519 with ML-KEM-768. Each connection negotiates its own keys, and the protection ends where that connection terminates.

| Scope | Configuration | What it covers |
| --- | --- | --- |
| Cloudflare Tunnel | The deployed connectors use QUIC with strict post-quantum mode enabled. | The connection from each connector to the Cloudflare edge. Browser and origin connections have separate TLS settings. |
| Encrypted DNS | The Technitium DNS server supports `X25519MLKEM768` for TLS 1.3. | DNS over HTTPS and DNS over TLS when the client and server negotiate the hybrid group. |
| Service mesh | Linkerd supports hybrid key exchange for mutual TLS between compatible proxies. | Connections between participating proxies. Mesh membership alone does not establish which group a session negotiated. |
| Encrypted manifests | SOPS rules specify hybrid `age` recipients. | The encrypted fields of files written with those recipients. Changing a rule does not re-encrypt existing files. |
| Database backups | The Tally PostgreSQL backup job specifies a hybrid `age` recipient. | The exported backup archive. The live database volume has a separate encryption policy. |

Key exchange and certificate signatures serve different purposes. Negotiating a hybrid group establishes how the peers derive session keys; it says nothing about the algorithm that signed their certificates.

## Workloads

The following examples illustrate how applications use the cluster. Some run continuously, others periodically or on demand.

| Area | Examples |
| --- | --- |
| Local AI and audio | vLLM serves Qwen models alongside Ollama. Riffado handles transcription, and ZeroClaw is the local personal agent on Matrix and iMessage. |
| Messaging and automation | Synapse hosts Matrix conversations. n8n coordinates workflows across services. |
| Media | Immich manages photos and video. Audiobookshelf serves spoken-word libraries. |
| Personal applications | Tally, Meerkat, and Jetlog provide finance, contact management, and flight logging tools. |
| Home automation | Homebridge and Scrypted connect devices and media sources to home automation systems. |
| Radio and research | The software-defined radio pipeline captures and decodes signals. Other projects cover aircraft tracking, astronomy, weather, and public disclosures. |
| Integrations | Custom Model Context Protocol (MCP) servers expose application functions to compatible clients, including media search and inventory queries. |

## Platform services

- **Compute:** The cluster combines ARM64 and AMD64 hosts. GPU workloads share the platform with general-purpose services, while radio applications require access to receiver hardware.
- **Networking and identity:** A Gateway API controller routes application traffic, certificates are issued automatically, and internal DNS and single sign-on cover integrated applications.
- **Secrets:** SOPS and ksops handle encrypted values in Git. External Secrets brings vault-managed values into Kubernetes.
- **Storage and recovery:** Longhorn provides distributed block storage. NAS-backed volumes accommodate larger datasets. Velero and application-specific exports support recovery at different levels.
- **Observability:** Prometheus collects metrics, Loki aggregates logs, and Grafana presents both in dashboards.

## How it fits together

```mermaid
flowchart LR
  Git[Private Git repo] --> Argo[Argo CD]
  Argo --> Platform[Platform: networking, storage, secrets]
  Argo --> Apps[Applications]
  Argo --> Obs[Observability]
  Secrets[SOPS-encrypted values] --> Argo
  Platform --> Apps
  Apps --> GPU[GPU inference]
  Apps --> Obs
```

Argo CD reconciles every application against the desired state in Git.

## Examples

Each example is adapted from a working deployment. Names, hosts, and versions are placeholders, so review them before use.

| Example | What it shows |
| --- | --- |
| [`argocd/`](examples/argocd/) | An app-of-apps root, plus an ApplicationSet that turns one small file per app into an Application. |
| [`sops-ksops/`](examples/sops-ksops/) | Encrypted secrets in Git, decrypted by Argo CD at render time. |
| [`llm-router/`](examples/llm-router/) | One endpoint for two model servers, with failover that is safe for streaming. |
| [`gpu-memory-gate/`](examples/gpu-memory-gate/) | Waiting for free memory before a model loads on a unified-memory host. |
| [`adsb/`](examples/adsb/) | An ADS-B receiver using a USB radio. |
| [`network-policy/`](examples/network-policy/) | Default-deny ingress that admits only the gateway. |

## Related

- [yoto-hub](https://github.com/RobertDWhite/yoto-hub): a standalone project that runs on this cluster.
- [whitematter.tech](https://whitematter.tech): posts about how parts of it were built.
