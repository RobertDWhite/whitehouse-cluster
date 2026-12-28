# Argo CD layout

`app-of-apps.yaml` is the only thing applied by hand. `applicationset.yaml` reads each file in `app-configs/` and creates an Application from it, so adding an app takes a few lines.

The typed overrides (`prune`, `selfHeal`) live in `templatePatch` because a boolean field in the base template cannot hold a `{{ }}` expression.

If you ever move the repository, check `repoURL` first. With `prune: true`, pointing Argo CD at a repository that lacks your manifests deletes the matching workloads.
