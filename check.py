import json
from pathlib import Path

resource = json.loads(Path("manifest.json").read_text())
spec = resource["spec"]
pod = spec["template"]["spec"]
container = pod["containers"][0]
assert pod["automountServiceAccountToken"] is False
assert container["securityContext"]["readOnlyRootFilesystem"]
assert pod["securityContext"]["runAsNonRoot"]
assert resource["kind"] == "Deployment"
assert spec["selector"]["matchLabels"] == spec["template"]["metadata"]["labels"]
assert spec["strategy"]["rollingUpdate"]["maxUnavailable"] == 0
for probe in ("readinessProbe", "livenessProbe"):
    assert str(container[probe]["tcpSocket"]["port"]) == container["command"][3]
