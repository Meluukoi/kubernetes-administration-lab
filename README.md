# Kubernetes Administration Lab

A local, hands-on Kubernetes lab focused on deployment, service discovery, recovery, declarative configuration and foundational security.

## Environment

- Docker Desktop with kind, Kubernetes v1.36.1
- Single-node local cluster
- NGINX Alpine Linux container image

## Architecture

```text
Browser (localhost:8083)
       | temporary port-forward
ClusterIP Service (lab-web-service)
       | selects app=lab-web
Deployment (lab-web)
       | ReplicaSet
       +-- Pod 1
       +-- Pod 2
       +-- Pod 3
ConfigMap (lab-content) -> read-only website content in each Pod
```

All resources are isolated in the lab namespace `k8s-lab`. The Service is internal; access from the Windows host uses a loopback-only port-forward.

## Hands-on exercises

- Created a namespace, Deployment, ReplicaSet, Pods and ClusterIP Service.
- Scaled from one to three replicas and observed automatic Pod replacement.
- Diagnosed an intentionally invalid image tag using Pod status and events, then rolled back the Deployment.
- Converted imperative resources into a declarative YAML manifest.
- Configured a ConfigMap, read-only content mount, HTTP readiness/liveness probes and CPU/memory requests and limits.
- Verified Service DNS and HTTP communication within the cluster.
- Simulated a Service selector mismatch, diagnosed empty EndpointSlices, and restored connectivity by reapplying the manifest.
- Verified that the workload lacks an automatically mounted ServiceAccount token and that the default ServiceAccount cannot list Secrets in the lab namespace.

## Reproduce the application

Prerequisite: Docker Desktop Kubernetes running with the `docker-desktop` context. From the repository root:

```powershell
kubectl --context docker-desktop apply -f lab.yaml
kubectl --context docker-desktop -n k8s-lab rollout status deployment/lab-web --timeout=120s
kubectl --context docker-desktop -n k8s-lab get deployments,pods,services,configmaps
kubectl --context docker-desktop -n k8s-lab port-forward service/lab-web-service 8083:80 --address 127.0.0.1
```

Open http://localhost:8083. Press Ctrl+C in the terminal to end port forwarding.

## Deployment evidence

Initial NGINX deployment:

![Initial NGINX deployment](screenshots/01-nginx-kubernetes.webp)

ConfigMap-backed custom application:

![Custom Kubernetes application](screenshots/02-configmap-web.webp)

See [Technical evidence](EVIDENCE.md) for selected verified results from scaling, fault recovery, networking and RBAC.

## Limitations

This is a single-node training lab, not a highly available production cluster. Image tags are mutable, probes are configured but their failure response was not separately tested, and the workload is not fully hardened. All content is fictional and no cloud or production credentials are included.

## Automation

Run `python scripts/verify_lab.py` to check replica readiness, Service
endpoints and application connectivity.

See [Lab runbook](docs/lab-runbook.md) for operations and troubleshooting.
