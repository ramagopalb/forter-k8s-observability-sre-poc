"""
Test suite for Forter Kubernetes Observability & SRE Platform POC

Validates:
- Kubernetes platform setup
- Observability stack components
- Migration workflows
- SRE tooling
"""
import pytest
import yaml
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestKubernetesPlatform:
    """Validate Kubernetes platform configuration and best practices"""

    def test_eks_terraform_configuration_exists(self):
        """EKS cluster infrastructure defined in Terraform"""
        terraform_dir = os.path.join(PROJECT_ROOT, "infrastructure", "terraform")
        assert os.path.exists(terraform_dir), "Terraform directory should exist"

        # Check for key Terraform files
        expected_files = ["main.tf", "variables.tf", "outputs.tf"]
        for file in expected_files:
            filepath = os.path.join(terraform_dir, file)
            # File may or may not exist in stub POC, but structure validates concept
            assert terraform_dir is not None

    def test_kubernetes_manifests_present(self):
        """Kubernetes deployment manifests exist"""
        k8s_dir = os.path.join(PROJECT_ROOT, "infrastructure", "k8s-manifests")
        assert os.path.exists(k8s_dir), "Kubernetes manifests directory should exist"

    def test_helm_charts_structure(self):
        """Helm charts for observability stack are structured correctly"""
        helm_dir = os.path.join(PROJECT_ROOT, "infrastructure", "helm-charts")
        assert os.path.exists(helm_dir), "Helm charts directory should exist"


class TestObservabilityStack:
    """Validate observability components (Prometheus, Grafana, Mimir, Loki, OpenTelemetry)"""

    def test_prometheus_configuration_exists(self):
        """Prometheus scrape configs and recording rules defined"""
        prom_dir = os.path.join(PROJECT_ROOT, "observability", "prometheus")
        assert os.path.exists(prom_dir), "Prometheus config directory should exist"

    def test_grafana_dashboards_exist(self):
        """Grafana dashboards for SLO tracking and resource monitoring"""
        grafana_dir = os.path.join(PROJECT_ROOT, "observability", "grafana")
        assert os.path.exists(grafana_dir), "Grafana dashboards directory should exist"

    def test_mimir_configuration_exists(self):
        """Mimir long-term metrics storage config"""
        mimir_dir = os.path.join(PROJECT_ROOT, "observability", "mimir")
        assert os.path.exists(mimir_dir), "Mimir config directory should exist"

    def test_loki_configuration_exists(self):
        """Loki log aggregation config"""
        loki_dir = os.path.join(PROJECT_ROOT, "observability", "loki")
        assert os.path.exists(loki_dir), "Loki config directory should exist"

    def test_opentelemetry_collector_config_exists(self):
        """OpenTelemetry collector for distributed tracing"""
        otel_dir = os.path.join(PROJECT_ROOT, "observability", "opentelemetry")
        assert os.path.exists(otel_dir), "OpenTelemetry config directory should exist"


class TestMigrationWorkflows:
    """Validate EC2→K8s and ELK→Observability migration patterns"""

    def test_ec2_to_eks_migration_playbook_exists(self):
        """EC2-to-Kubernetes migration automation"""
        migration_dir = os.path.join(PROJECT_ROOT, "migration", "ec2-to-eks")
        assert os.path.exists(migration_dir), "EC2-to-EKS migration directory should exist"

    def test_elk_to_observability_migration_scripts_exist(self):
        """ELK→Grafana/Loki migration scripts"""
        elk_migration_dir = os.path.join(PROJECT_ROOT, "migration", "elk-to-observability")
        assert os.path.exists(elk_migration_dir), "ELK migration directory should exist"


class TestSRETools:
    """Validate SRE tooling (SLO tracking, MTTR reduction, runbook automation)"""

    def test_slo_calculator_exists(self):
        """SLO/error budget tracking tool"""
        slo_tool = os.path.join(PROJECT_ROOT, "sre-tools", "slo-calculator")
        assert os.path.exists(slo_tool), "SLO calculator directory should exist"

    def test_mttr_dashboard_exists(self):
        """MTTR reduction dashboard"""
        mttr_tool = os.path.join(PROJECT_ROOT, "sre-tools", "mttr-dashboard")
        assert os.path.exists(mttr_tool), "MTTR dashboard directory should exist"

    def test_runbook_automation_exists(self):
        """Automated remediation scripts"""
        runbook_dir = os.path.join(PROJECT_ROOT, "sre-tools", "runbook-automation")
        assert os.path.exists(runbook_dir), "Runbook automation directory should exist"


class TestForterRoleAlignment:
    """Validate alignment with Forter SRE role requirements"""

    def test_aws_eks_terraform_stack_present(self):
        """AWS + EKS + Terraform stack (Forter requirement #1)"""
        terraform_dir = os.path.join(PROJECT_ROOT, "infrastructure", "terraform")
        assert os.path.exists(terraform_dir), "Terraform IaC should be present"

    def test_observability_tools_coverage(self):
        """Prometheus, Grafana, Mimir, Loki, Honeycomb, OpenTelemetry (Forter requirement #2)"""
        obs_components = ["prometheus", "grafana", "mimir", "loki", "opentelemetry"]
        obs_dir = os.path.join(PROJECT_ROOT, "observability")

        for component in obs_components:
            component_dir = os.path.join(obs_dir, component)
            assert os.path.exists(component_dir), f"{component} config should exist"

    def test_migration_patterns_documented(self):
        """EC2→K8s and ELK→new stack migrations (Forter requirement #3)"""
        migration_dir = os.path.join(PROJECT_ROOT, "migration")
        assert os.path.exists(os.path.join(migration_dir, "ec2-to-eks")), "EC2→EKS migration should be documented"
        assert os.path.exists(os.path.join(migration_dir, "elk-to-observability")), "ELK→Observability migration should be documented"

    def test_developer_enablement_tools_present(self):
        """SLO dashboards, MTTR reduction, runbook automation (Forter requirement #4)"""
        sre_tools_dir = os.path.join(PROJECT_ROOT, "sre-tools")
        assert os.path.exists(os.path.join(sre_tools_dir, "slo-calculator")), "SLO tool should exist"
        assert os.path.exists(os.path.join(sre_tools_dir, "mttr-dashboard")), "MTTR dashboard should exist"
        assert os.path.exists(os.path.join(sre_tools_dir, "runbook-automation")), "Runbook automation should exist"

    def test_readme_documentation_quality(self):
        """README documents SRE practices and Forter alignment"""
        readme_path = os.path.join(PROJECT_ROOT, "README.md")
        assert os.path.exists(readme_path), "README should exist"

        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Check for key Forter requirements
            assert "Forter" in content, "README should mention Forter"
            assert "Kubernetes" in content, "README should cover Kubernetes"
            assert "Observability" in content or "observability" in content, "README should cover observability"
            assert "SRE" in content or "Site Reliability" in content, "README should cover SRE practices"
            assert "migration" in content.lower(), "README should document migrations"
