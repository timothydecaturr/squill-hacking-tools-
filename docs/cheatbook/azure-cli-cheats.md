# Azure CLI Cheat‑Book (Squillive)

Purpose: Common Azure CLI commands for inspection, logging, and safe cloud operations.

Authenticate
- az login
  - Log in to Azure interactively.
- az account set --subscription <sub-id>
  - Select a subscription.

Resource listing
- az resource list --resource-group MyRG
  - List resources in a resource group.
- az vm list -o table
  - List VMs in the subscription.

Monitoring & logs
- az monitor activity-log list --max-events 50
  - Recent activity log entries.
- az monitor metrics list --resource /subscriptions/<id>/resourceGroups/<rg>/providers/Microsoft.Compute/virtualMachines/<vm>
  - List metrics for a VM.

Access & RBAC
- az role assignment list --assignee <object-id>
  - List role assignments for an identity.

Safety notes
- Use least privilege and service principals for automation. Do not disclose credentials in code or logs.
