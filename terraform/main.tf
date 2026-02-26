# Terraform configuration for local demo infrastructure provisioning.
terraform {
  required_version = ">= 1.5.0"

  required_providers {
    # Null provider is used to simulate provisioning steps locally.
    null = {
      source  = "hashicorp/null"
      version = "~> 3.2"
    }
  }
}

# Simulates infrastructure provisioning using local commands.
resource "null_resource" "local_demo_environment" {
  triggers = {
    project = "ai-driven-disaster-response"
  }

  provisioner "local-exec" {
    command = "echo 'Provisioning local demo environment for Minikube deployment'"
  }
}

# Output to confirm provisioning simulation completed.
output "environment_status" {
  value = "Local demo infrastructure provisioned (simulated)."
}
