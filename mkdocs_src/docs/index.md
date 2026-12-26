# Cloud-V Documentation

## Overview

Cloud-V is a community platform that accelerates the global adoption of RISC-V ISA by providing free access to RISC-V compute resources for open-source projects worldwide.

**Funded by:** RISE (RISC-V Software Ecosystem) and RISC-V International

## What Cloud-V Offers

Cloud-V provides free access to real RISC-V boards:

- **GitHub Actions runners**: install the Cloud-V GitHub App and add a board label to `runs-on:`. Read [GitHub Actions on RISC-V](setting_up_github_runner.md).
- **GitLab CI runners**: create a project runner in your GitLab and register its token at [cloud-v.co/gitlab-riscv-runner](https://cloud-v.co/gitlab-riscv-runner). Read [GitLab CI on RISC-V](setting_up_gitlab_runner.md).
- **SSH environments**: your own environment on a real board, with root access, that you ask for at [cloud-v.co/ssh-access](https://cloud-v.co/ssh-access). Read [SSH environments on RISC-V](ssh_environments.md) for what you get, what you can and cannot do, and how to ask for one. For a login on the board itself (no root), more time or other boards, see [Direct access to a board](ssh_environments.md#direct-access-to-a-board).
- **LAVA lab**: boot and test your Linux kernel builds on a lab board; for OpenSBI or U-Boot testing, ask us first. Ask for an account through the [contact form](https://cloud-v.co/contact), choosing **KernelCI (LAVA webserver)**, and read [Getting Access to LAVA](getting_started_lava.md).

![Ways to use Cloud-V's RISC-V boards. GitHub Actions: install the Cloud-V GitHub App, add a board label to runs-on and push; every job runs in a fresh container on a real board, on a runner that is usually ready within a few minutes. GitLab CI, for gitlab.com or your own GitLab on the internet: create a project runner in your GitLab and register its token with Cloud-V; your runner runs on a real board for 30 days. SSH environment: ask on the website, confirm your email, a person approves, and when it is ready you connect with ssh; you get your own Debian container on a shared board, with root, for 7 or 14 days; to keep going after that, you ask again and wait your turn. LAVA lab: ask for an account and submit LAVA jobs; your Linux kernel build is booted and tested on a lab board; for firmware (OpenSBI, U-Boot), ask first. Which one to pick: automatic tests for every push, GitHub Actions or GitLab CI; interactive work in a shell, an SSH environment; booting and testing your own kernel, the LAVA lab; a login on the board without root, more time or other boards, direct access through the contact form.](doc_images/cloudv-overview.svg)

The boards and their specifications are listed on [Compute Instance Specifications](compute_instances.md).

## RISC-V Ecosystems Lab Partner

Cloud-V is a RISC-V Ecosystem Lab Partner. For more information, visit [https://riscv.org/developers/labs/](https://riscv.org/developers/labs/)

<img src="doc_images/rvel_logo.png" width="30%">


## Connect With Us

- **Website:** [https://cloud-v.co](https://cloud-v.co)
- **Discord:** Join the RISC-V Software Ecosystem community at [https://discord.gg/H7EGrzV93p](https://discord.gg/H7EGrzV93p)
- **YouTube:** [@Cloud-V](https://www.youtube.com/@Cloud-V)
- **Email:** cloud-v@10xengineers.ai
