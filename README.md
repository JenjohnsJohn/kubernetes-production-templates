# kubernetes-production-templates

Check rollout limits and probe ports for a two-replica Deployment.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python check.py
```

## Example

Run `kubectl apply --dry-run=server -f manifest.json` against a disposable test namespace with a configured context. The sample serves an empty directory on port 8080. For a recovery drill, change the readiness port in a local copy. The test should fail. Restore the matching port and rerun. See [probe configuration](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).

## Limitations

CI checks manifest invariants offline. Validate image digests, namespace policies, application health and resource sizing in staging before adoption.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
