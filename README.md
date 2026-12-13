## Phase 4 — Amazon Elastic Container Registry (ECR)

CloudPulse Lite uses Amazon ECR as its private container registry for storing and distributing Docker images.

### ECR Configuration

| Configuration | Value |
|---|---|
| Repository | cloudpulse-lite |
| AWS Region | eu-west-2 (London) |
| Visibility | Private |
| Encryption | AES256 |
| Image Tag Mutability | Immutable |
| Vulnerability Scanning | Basic |
| Scan on Push | Enabled |
| Lifecycle Policy | Five most recently pushed images |
| Application Version | 1.0.0 |
| Container Platform | linux/amd64 |

### Implementation

- Created and configured a private ECR repository.
- Authenticated Docker using temporary ECR credentials.
- Tagged and pushed the locally tested Docker image.
- Configured an image lifecycle policy to control storage costs.
- Retrieved the image from ECR and tested the application locally.
- Verified container runtime behaviour and application health.

### Troubleshooting

**OCI Image Index Scanning**

Amazon ECR returned an UnsupportedImageTypeException when attempting to scan the image by its version tag.

Using the AWS CLI and Docker Buildx imagetools, the image structure was investigated. The version tag referenced an OCI image index containing a linux/amd64 container image manifest and an attestation manifest.

The platform-specific SHA-256 digest was identified as the appropriate scanning target without rebuilding the image or disabling tag immutability.

Final vulnerability scan results remain pending verification.

**Docker Container Deployment**

A test container was incorrectly created using the docker:latest image, resulting in a Docker API connection failure and a subsequent container name conflict.

The failed container was identified using docker ps -a and docker logs, removed, and recreated using the correct ECR image reference.

### Security and Cost Optimisation

- Private container registry.
- Encryption at rest.
- Immutable version tags.
- Temporary registry authentication credentials.
- Automated image expiration policy.
- Non-root container execution.
- Multi-stage Docker build.
- No additional compute infrastructure provisioned during this phase.

## Container Security and Vulnerability Remediation

Amazon ECR Basic Scanning was used to identify vulnerabilities in the CloudPulse Lite Docker image.

### Remediation Process

- Identified vulnerable Debian operating system packages.
- Refreshed the Python base image.
- Investigated available Debian security updates.
- Incorporated OS package upgrades into both Docker build stages.
- Rebuilt the application as version 1.0.1.
- Pushed the updated image to Amazon ECR.
- Rescanned the updated image and compared vulnerability findings.

### Security Results

| Package | Before (1.0.0) | After (1.0.1) |
|---|---:|---:|
| OpenSSL | 9 | 0 |
| glibc | 2 | 0 |
| util-linux | 4 | 4 |
| Perl | 0 | 1 |
| Total HIGH findings | 15 | 5 |

**Net reduction in HIGH severity findings: 66.7%.**

### Security Controls

- Multi-stage Docker builds.
- Non-root container execution.
- Private Amazon ECR repository.
- Immutable image tags.
- Automated vulnerability scanning.
- Container health checks.

### Remaining Security Risks

Five HIGH severity findings remain associated with util-linux and Perl. Further patch availability and vulnerability applicability require review.

The application is intended for a controlled learning environment. Production security approval has not been granted.
## Manual AWS Deployment and Infrastructure Cleanup

### Infrastructure Provisioned

- Dedicated VPC and public subnet
- Internet gateway and custom route table
- Security group with no inbound rules
- Amazon Linux 2023 EC2 instance (t3.micro)
- Encrypted gp3 EBS root volume
- IAM role with least-privilege ECR pull permissions
- AWS Systems Manager Session Manager
- Docker container with automatic restart policy

### Security Implementation

- No public SSH or HTTP access
- Secure application access through SSM port forwarding
- Temporary AWS credentials through IAM roles
- IMDSv2 enforced
- Non-root Docker container
- Linux capabilities dropped
- Container privilege escalation restricted
- Immutable ECR image tags
- ECR vulnerability scanning

### Container Security Improvements

The application image was upgraded from version 1.0.0 to 1.0.1 to apply available operating system security patches.

| Metric | Version 1.0.0 | Version 1.0.1 |
|---|---:|---:|
| Critical vulnerabilities | 0 | 0 |
| High vulnerabilities | 15 | 5 |
| Medium vulnerabilities | 11 | 2 |
| Low vulnerabilities | 3 | 0 |
| Total findings | 29 | 7 |

The remediation reduced total reported vulnerabilities by approximately 75.9% and high-severity findings by 66.7%.

Remaining findings require further remediation before production use.

### Infrastructure Cleanup

The manual infrastructure cleanup followed a dependency-aware deletion process:

1. Close Systems Manager sessions.
2. Terminate the EC2 instance.
3. Verify EBS volume and public IPv4 cleanup.
4. Delete the custom security group.
5. Disassociate and delete the custom route table.
6. Detach and delete the internet gateway.
7. Delete the public subnet and VPC.
8. Remove the IAM instance profile.
9. Detach IAM policies and delete the custom role and policy.
10. Perform final resource and billing verification.

### Retained Resources

The Amazon ECR repository and application image versions 1.0.0 and 1.0.1 are intentionally retained for future automated deployments.

ECR storage may continue to incur charges.

### Lessons Learned

- AWS infrastructure resources have dependencies that must be respected during deletion.
- IAM policies must be detached before deletion.
- EBS volumes can generate charges after EC2 termination if not deleted.
- Container image indexes and platform-specific manifests require different vulnerability scanning approaches.
- Infrastructure as Code can reduce manual configuration errors and simplify repeatable deployments.

### Next Stage

Rebuild the deployment infrastructure using modular Terraform configuration to achieve repeatability, consistency and automated infrastructure lifecycle management.