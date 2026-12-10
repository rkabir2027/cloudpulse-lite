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