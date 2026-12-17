# Technical Evidence

Selected sanitized excerpts and observations from the executed lab, not complete raw transcripts.

## Cluster and workload

Node status: Ready; version v1.36.1; context docker-desktop.

The initial Deployment was 1/1 ready. The scale command requested three replicas, and subsequent output showed 3/3 ready and three Running Pods.

## Self-healing

A disposable Pod was deleted. A new Pod appeared with a different name and recent age; three Pods were again Running. The Deployment retained the desired replica count.

## Failed image rollout

Applied an intentionally nonexistent image tag. Pod events showed:

```text
ErrImagePull
ImagePullBackOff
```

The detailed event reported the image tag was not found. The old three replicas remained available. Recovery:

```powershell
kubectl --context docker-desktop -n k8s-lab rollout undo deployment/lab-web
kubectl --context docker-desktop -n k8s-lab rollout status deployment/lab-web --timeout=60s
```

Observed result:

```text
deployment "lab-web" successfully rolled out
```

## Declarative deployment and service discovery

After applying lab.yaml, three updated Pods were running and ready. An internal request by Service name returned:

```html
<h1>Kubernetes Administration Lab</h1>
<p>Application status: Operational</p>
<p>Managed by Kubernetes</p>
```

## Service selector incident

Intentionally changed the Service selector to a label that matched no Pods. EndpointSlice output showed:

```text
PORTS     ENDPOINTS
<unset>   <unset>
```

An internal HTTP request failed with Connection refused (exit code 1). Reapplying lab.yaml configured only the Service; namespace, ConfigMap and Deployment were unchanged. Repeating the HTTP request returned the custom application content.

## Security validation

Token existence check (without reading any token contents):

```text
TOKEN_NOT_MOUNTED
```

Authorization test:

```powershell
kubectl --context docker-desktop -n k8s-lab auth can-i list secrets --as=system:serviceaccount:k8s-lab:default
```

Observed output:

```text
no
```

These checks demonstrate limited API access in this lab, not a complete RBAC or cluster security audit.

Private paths, browser details, transient internal IP addresses, unnecessary identifiers and raw logs are intentionally omitted.

## Python Health-Check Validation

The initial failure test exposed a null EndpointSlice handling bug.
The script was corrected and retested.

Failure: replicas PASS, endpoints FAIL, connectivity FAIL, exit code 1.
Recovery: all three checks PASS.
