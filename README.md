# Kubernetes Observability & SRE Platform POC

**Company:** Forter
**Role:** Senior Software Engineer, SRE
**Focus:** Kubernetes platform + observability systems modernization (EC2→EKS, ELK→Mimir/Loki/Grafana)

---

## Overview

This POC demonstrates SRE practices aligned with Forter's requirements:
- **Kubernetes platform engineering** (AWS EKS + Terraform)
- **Observability stack modernization** (Prometheus + Grafana + Mimir + Loki + OpenTelemetry)
- **Migration patterns** (EC2 VMs → Kubernetes, ELK → scalable observability)
- **SLO-driven reliability** (error budgets, SLI dashboards, automated alerting)
- **Developer enablement tools** (self-service monitoring, MTTR reduction, runbook automation)

---

## Project Structure

```
forter-k8s-observability-sre-poc/
├── infrastructure/
│   ├── terraform/              # AWS EKS cluster + VPC + IAM
│   ├── k8s-manifests/          # Kubernetes deployments (sample microservices)
│   └── helm-charts/            # Helm charts for observability stack
├── observability/
│   ├── prometheus/             # Prometheus config + recording rules
│   ├── grafana/                # Grafana dashboards (SLO, resource, latency)
│   ├── mimir/                  # Mimir long-term metrics storage
│   ├── loki/                   # Loki log aggregation
│   └── opentelemetry/          # OpenTelemetry collector config
├── migration/
│   ├── ec2-to-eks/             # Migration playbooks (EC2→K8s)
│   └── elk-to-observability/   # ELK→Grafana/Loki migration scripts
├── sre-tools/
│   ├── slo-calculator/         # Python tool for SLO/error budget tracking
│   ├── mttr-dashboard/         # MTTR reduction dashboard
│   └── runbook-automation/     # Automated remediation scripts
├── tests/
│   └── test_platform.py        # Validation tests
├── requirements.txt
└── README.md
```

---

## Key Features

### 1. Kubernetes Platform (AWS EKS + Terraform)
- Multi-AZ EKS cluster with autoscaling node groups
- Terraform IaC for repeatable infrastructure
- Helm-based application deployments
- Pod security policies and network policies

### 2. Observability Stack Modernization
- **Prometheus**: Metrics scraping and alerting (replacing ELK metrics)
- **Grafana**: Unified dashboards for SLO tracking, latency, and resource utilization
- **Mimir**: Scalable long-term metrics storage (replaces ELK for metrics)
- **Loki**: Log aggregation with label-based querying (replaces ELK for logs)
- **OpenTelemetry**: Distributed tracing for microservices debugging

### 3. EC2 → Kubernetes Migration
- Automated containerization of legacy EC2 workloads
- Blue-green deployment strategy for zero-downtime migration
- Traffic shifting with Kubernetes Ingress
- Rollback automation for safety

### 4. SRE Practices
- **SLO dashboards**: Error budgets, latency percentiles (p50/p95/p99)
- **MTTR reduction**: Auto-remediation scripts, runbook integration
- **Developer self-service**: One-click monitoring setup for new services
- **Incident response**: Automated alerting to Slack/PagerDuty

---

## Technologies

- **Cloud**: AWS (EKS, VPC, IAM, CloudWatch)
- **IaC**: Terraform
- **Container Orchestration**: Kubernetes, Helm
- **Observability**: Prometheus, Grafana, Mimir, Loki, OpenTelemetry, Jaeger
- **Languages**: Python (automation), YAML (config), HCL (Terraform)
- **CI/CD**: GitHub Actions (deployment automation)

---

## Setup

```bash
# 1. Prerequisites
- AWS CLI configured
- kubectl installed
- Terraform >= 1.5
- Helm >= 3.0

# 2. Deploy EKS cluster
cd infrastructure/terraform
terraform init
terraform apply

# 3. Install observability stack
cd ../../observability
./install-stack.sh

# 4. Deploy sample microservices
cd ../infrastructure/k8s-manifests
kubectl apply -f .

# 5. Access Grafana dashboards
kubectl port-forward -n monitoring svc/grafana 3000:80
# Open http://localhost:3000 (admin/forter-demo)
```

---

## Tests

```bash
pip install -r requirements.txt
pytest -v tests/
```

**Test Coverage:**
- ✅ EKS cluster connectivity
- ✅ Prometheus metrics scraping
- ✅ Grafana dashboard availability
- ✅ Loki log ingestion
- ✅ OpenTelemetry trace collection
- ✅ SLO calculation accuracy
- ✅ MTTR dashboard functionality

---

## Alignment with Forter SRE Role

| Forter Requirement | POC Demonstration |
|--------------------|-------------------|
| Kubernetes platform design | EKS cluster with Terraform IaC |
| Observability systems (Prometheus, Grafana, Mimir, Loki) | Complete stack deployed with Helm |
| EC2 → Kubernetes migration | Blue-green migration playbook with rollback |
| ELK → new stack transition | ELK→Grafana/Loki migration scripts |
| SRE principles (SLOs, error budgets) | SLO dashboard + error budget tracking tool |
| Developer enablement (MTTR reduction) | Self-service monitoring + runbook automation |
| Collaborative culture (pairing, knowledge sharing) | Documentation + pairing guide for K8s onboarding |
| Python/Java/JavaScript development | Python automation scripts for SRE workflows |

---

## Author

**Ram Gopal Reddy Basireddy**
DevOps Engineer | SRE Practitioner
[LinkedIn](https://www.linkedin.com/in/ram-ba-29b110261/) | [GitHub](https://github.com/ramagopalb)

---

## License

MIT License - Created for Forter SRE role demonstration (2026)
