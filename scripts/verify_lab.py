import json
import subprocess

BASE = ["kubectl", "--context", "docker-desktop", "-n", "k8s-lab"]


def kubectl(*args):
    return subprocess.run(
        BASE + list(args),
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    ).stdout


def main():
    deployment = json.loads(kubectl("get", "deployment", "lab-web", "-o", "json"))
    desired = deployment["spec"]["replicas"]
    ready = deployment["status"].get("readyReplicas", 0)

    endpoints = json.loads(kubectl(
        "get", "endpointslices", "-l",
        "kubernetes.io/service-name=lab-web-service", "-o", "json"
    ))
    active = sum(
        1 for item in endpoints["items"]
        for endpoint in (item.get("endpoints") or [])
        if endpoint["conditions"].get("ready") is True
    )

    response = kubectl("exec", "deployment/lab-web", "--",
                       "wget", "-T", "5", "-qO-", "http://lab-web-service") if active else ""

    checks = {
        "Deployment replicas": desired > 0 and ready == desired,
        "Service endpoints": active == desired,
        "Application connectivity": "Kubernetes Administration Lab" in response,
    }

    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")

    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (subprocess.SubprocessError, OSError, ValueError, KeyError):
        print("Health check failed: command or response error.")
        raise SystemExit(1)

