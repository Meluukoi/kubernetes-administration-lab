# Lab Runbook

1. Apply the configuration: kubectl --context docker-desktop apply -f lab.yaml
2. Verify resources: kubectl --context docker-desktop -n k8s-lab get deployments,pods,services
3. Run automated verification: python scripts/verify_lab.py
4. For failed deployments, inspect Pod events and use rollout undo.
5. For failed Service connectivity, inspect selectors and EndpointSlices.
6. Reapply lab.yaml to restore the intended configuration.
