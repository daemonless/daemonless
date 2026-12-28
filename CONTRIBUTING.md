# Contributing to Daemonless

Thank you for contributing to Daemonless! For the full step-by-step walkthrough,
see the [Contributing Quickstart](https://daemonless.io/guides/contributing-quickstart/)
and [Development Guide](https://daemonless.io/guides/development/).

## LLM / AI Policy

If your contribution is aided by LLMs or coding agents, read our
[LLM / AI Contribution Policy](LLM_POLICY.md) first. You are 100% responsible
for your submissions, and AI-generated text is not permitted in pull requests,
issues, or community discussions.

## Quick Setup (FreeBSD)

```sh
# Install dbuild and required build tools
pkg install sysutils/py-dbuild podman-suite ocijail jq security/trivy devel/py-pyyaml devel/git

# Optional: for screenshot-based visual regression testing
pkg install chromium www/py-selenium graphics/py-scikit-image

# Verify your host environment
dbuild ci-test-env
```

## Build & Test Workflow

```sh
# Scaffold a new image
mkdir myapp && cd myapp
git init
dbuild init

# Render Containerfile* and README.md from compose.yaml and Containerfile*.j2
dbuild generate

# Build and run Container Integration Tests (CIT)
dbuild build
dbuild test
```

## Where Contributions Go

| Type | Where |
|------|-------|
| **New images** | Ask on [Discord](https://discord.gg/Kb9tkhecZT) for a new repo under `daemonless/` |
| **Image fixes** | Pull request on the image's repo (`daemonless/<app>`) |
| **Build & test tooling** | `daemonless/dbuild` |
| **CI workflows** | `daemonless/workflows` |
| **fjord UI & CLI** | `daemonless/fjord` |
| **Documentation** | `daemonless/daemonless-io` |

## Image Checklist

Before opening a pull request, verify:

- [ ] `compose.yaml` declares public metadata, env vars, volumes, ports, and deployment examples
- [ ] `Containerfile*.j2` defines image construction and renders public labels from `compose.yaml`
- [ ] `dbuild generate` has refreshed generated `Containerfile*` and `README.md` artifacts
- [ ] Service runs as `bsd` (via `/init` on `base-exec`, or `exec dsu bsd ...` on `base-rcd`)
- [ ] `.daemonless/config.yaml` defines build variants and CIT test configuration
- [ ] `.github/workflows/build.yaml` is configured
- [ ] Upstream license is verified with an exact [SPDX identifier](https://spdx.org/licenses/)
- [ ] `dbuild build && dbuild test` passes locally

## Further Reading

- [Contributing Quickstart](https://daemonless.io/guides/contributing-quickstart/)
- [Service Source Files](https://daemonless.io/guides/service-anatomy/)
- [Development Guide](https://daemonless.io/guides/development/)
- [dbuild](https://daemonless.io/guides/dbuild/)
- [Quality Gates (CIT)](https://daemonless.io/guides/dbuild/cit/)
- [CI/CD Pipeline](https://daemonless.io/guides/dbuild/ci/)
- [Image Tagging](https://daemonless.io/guides/tagging/)
- [OCI Compliance](https://daemonless.io/guides/oci-compliance/)
- [Discord Community](https://discord.gg/Kb9tkhecZT)
