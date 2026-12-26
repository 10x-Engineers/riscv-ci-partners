# GitHub Actions on RISC-V

Cloud-V gives your GitHub repository free CI runners on physical RISC-V
boards. You install a GitHub App once, point your workflow at a board, and
push. There is no account to create, no token to paste, and nothing to renew.

## Quick start

1. Install the [Cloud-V GitHub Runners app](https://github.com/apps/cloud-v-github-runners)
   on your repository. You can pick specific repositories or all of them, and
   change the selection later from your GitHub settings.
2. Add a board label to `runs-on:` in your workflow file.
3. Push. Cloud-V prepares a runner for each queued job on a real board, usually
   within a few minutes, and the job starts.

A complete workflow:

```yaml
name: RISC-V CI
on: [push, pull_request]
permissions:
  contents: read       # jobs get a read-only GITHUB_TOKEN

jobs:
  build-and-test:
    runs-on: [self-hosted, visionfive2]
    steps:
      - uses: actions/checkout@v4

      - name: Build
        run: |
          make clean
          make all

      - name: Test
        run: make test
```

## Boards and labels

Use any label from the row you want. The alternates exist so you do not have
to remember our exact spelling.

| Board | Labels | CPU | Cores | ISA |
| --- | --- | --- | --- | --- |
| StarFive VisionFive 2 | `visionfive2`, `vf2`, `vision-five-2` | JH7110 1.5 GHz | 4 | RV64GC, Zba, Zbb |
| Banana Pi BPI-F3 | `banana-pi-f3`, `bpi-f3`, `banana-pi` | SpacemiT K1 1.6 GHz | 8 | RVA22, RVV 1.0 |
| Milk-V Pioneer | `milkv-pioneer`, `pioneer`, `milk-v-pioneer` | SG2042 2 GHz | 64 | RV64GC, XTheadVector (draft RVV 0.7.1) |
| Milk-V Jupiter 2 | `milkv-jupiter2`, `jupiter2`, `milk-v-jupiter2` | SpacemiT K3 (X100) 2.15 GHz | 8 | RVA23, RVV 1.0, H |

Full hardware details live on the
[compute instances page](https://10x-engineers.github.io/riscv-ci-partners/compute_instances/).

Be honest with yourself about speed: these boards are slower than x86 hosted
runners, and that is the point. You are testing on the real thing.

## How runners work

Every job runs in a fresh container, on a runner prepared for that job. When
the job finishes, its runner deregisters itself and is gone. Nothing carries
over between jobs: no leftover files, no half-installed packages, no stale
credentials. If your workflow needs a package, install it in a step, every
time:

```yaml
- name: Install dependencies
  run: |
    sudo apt update
    sudo apt install -y python3 cmake ninja-build
```

Things worth knowing about this model:

![Timeline after a push that queues Jobs 1, 2 and 3 for visionfive2 and Job A for banana-pi-f3. Every job gets a fresh runner of its own, which usually takes one to three minutes to prepare. Two visionfive2 slots are free, so Jobs 1 and 2 run at the same time, each on its own runner. Job 3 waits in line until Job 1 has finished and its runner is removed; then a runner is prepared for Job 3 in that slot. After your jobs the slots go to the next jobs in line, from any repository. Job A runs at the same time on a banana-pi-f3 board, which has its own line.](doc_images/github-runners-timeline.svg)

- Every job waits while its runner is prepared on a board, usually one to three
  minutes.
- Each board runs a set number of jobs at once. While slots are free, your jobs
  run in parallel, also on the same board type. For a large matrix the runners
  come up a few at a time.
- When every slot of a board type is taken, your job waits in line. The
  repository with the fewest runners goes first, then the oldest job, so one
  large matrix does not hold up everybody else.
- Most boards serve every repository: when a job finishes, its slot goes to the
  next job in line. Some boards can be reserved. There a slot stays with one
  repository for some days, and other jobs for that board type may have to wait
  longer.
- A job needs one of the board labels from the table above. A job that asks only
  for `self-hosted`, or for `riscv64` without a board label, gets no runner of
  its own.
- GitHub cancels a job that has waited for 24 hours. This is GitHub's limit for
  self-hosted runners.
- Runner names look like `owner-repo-board-a1b2c3d4`. You will see them under
  Settings, Actions, Runners in your repository, appearing and disappearing
  as jobs run, which is normal.
- Other repositories' CI runs on the same boards, so treat them as untrusted
  machines. Run jobs that use valuable secrets, such as deploy keys or
  release tokens, on GitHub-hosted or your own runners, and give jobs that
  run here only the `permissions:` they need, for example `contents: read`.

## What is inside the runner

Jobs run in a container from our open source runner image,
[`cloudv10x/github-actions-riscv`](https://hub.docker.com/r/cloudv10x/github-actions-riscv),
built on Ubuntu 24.04 for riscv64. Your job gets the newest build of that
image. When a board cannot fetch it in time, your job gets the last one the
board has. The image ships the usual base: gcc, make, git, curl, sudo, and
Docker.

The runner itself is the community RISC-V port of the GitHub Actions runner,
maintained at
[Cloud-V-10xE/github-runner-riscv](https://github.com/Cloud-V-10xE/github-runner-riscv).
GitHub does not officially support RISC-V runners yet, and this port is what
makes the whole thing work. It is the same port other public RISC-V CI
efforts build on.

## Using Docker in your jobs

Docker works inside your jobs without any special flags:

```yaml
- name: Run something in a container
  run: docker run --rm riscv64/debian:trixie-slim uname -m
```

Images you pull are cached on the board itself, so a pull that was slow once
is fast the next time, even though your runner is new. The boards are shared
machines, so avoid pulling enormous images you do not need.

## Checking on things

Your repository's Settings, Actions, Runners page shows the runners of your
current jobs. An empty list only means that none of your jobs is being served
right now. Fleet wide board status is public at
[monitor.cloud-v.co](https://monitor.cloud-v.co).

## Troubleshooting

**The job sits in queued and nothing happens.** Three causes cover almost
every case. A label does not match: the job needs a board label from the table
above, and next to it only `self-hosted`, `linux` or `riscv64`. The App is not
installed on this particular repository, so check your installation's repository
list. Or the job is waiting in line because every slot of that board type is
taken. It keeps its place in the line, so there is no need to cancel and re-run
it. After 24 hours in the queue GitHub cancels it; then run it again. If it is
still queued after a few hours, write to us.

**A runner is idle, but my job stays queued.** GitHub decides when a job may
start. With `strategy.max-parallel` or a `concurrency` group in the workflow it
holds jobs back until earlier ones have finished, even when a runner is ready.

**A package will not install.** RISC-V support across the package ecosystem
is still growing, and some packages have no riscv64 build yet. Building from
source usually works, and our hosted
[RISC-V package repository](https://cloud-v.co/risc-v-resources) covers some
of the common gaps.

**Something else.** Write to cloud-v@10xengineers.ai with your repository
name, the board label you used, and what you saw, or ask on our
[Discord](https://discord.gg/H7EGrzV93p). Real people read both.

## FAQ

**Can one repository use several board types?**
Yes. Each board type has its own boards and its own line, and jobs on different
board types run in parallel.

**Can I run several jobs in parallel on the same board type?**
Yes, as far as slots are free. Every job gets a runner of its own.

**Do packages I install stick around?**
No, and that is deliberate. Every job starts clean. Put your dependencies in
a workflow step and they will be there every time, on any runner.

**Do I need a Cloud-V account?**
No. The GitHub App installation is the whole setup.

**Is this safe to rely on for real projects?**
Yes. Projects including llama.cpp run their RISC-V CI on this service. If a
board goes down, provisioning moves to another board of the same type. The
boards are shared, though, so keep valuable secrets away from jobs that run
here, as [How runners work](#how-runners-work) explains.

**How do I stop using it?**
Uninstall the App from the repository. Anything ours disappears on its own.

**Which boards could be added?**
More boards exist in the fleet than are listed here, and we enable them by
demand. If your project needs a specific board, email us at cloud-v@10xengineers.ai or ask on [Discord](https://discord.gg/H7EGrzV93p).