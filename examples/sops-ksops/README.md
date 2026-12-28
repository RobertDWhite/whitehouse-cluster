# Encrypted secrets with SOPS and ksops

1. Create a key: `age-keygen -o key.txt`. Keep it out of Git and back it up somewhere safe.
2. Put the public recipient in `.sops.yaml`.
3. Write a normal Secret as `secret.sops.yaml`, then run `sops -e -i secret.sops.yaml` before committing.
4. Give the Argo CD repo-server the private key and the `ksops` binary, and enable `--enable-alpha-plugins --enable-exec` for Kustomize.

Encryption hides values only. Names, namespaces, and file paths stay readable, so consider keeping the repository private too. Changing a recipient does not re-encrypt existing files or older commits; rotate the secrets themselves.
