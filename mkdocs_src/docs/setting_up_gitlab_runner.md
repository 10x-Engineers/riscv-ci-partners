# GitLab CI on RISC-V

Cloud-V gives your GitLab project free CI runners on physical RISC-V boards.
This works with projects on gitlab.com and with self-hosted GitLab servers,
and there is no Cloud-V account to create. You create a runner in your own
GitLab, hand us its token, and we run that runner on real hardware for you.

## Quick start

Other projects' CI runs on the same boards. Before step 1, read
[Secrets and shared boards](#secrets-and-shared-boards): depending on what
your project keeps in GitLab, it may tell you to register a separate
project instead of this one.

1. In your GitLab project, go to Settings, CI/CD, Runners, and press
   New project runner. On that screen:
     - Tags: give the runner a tag that no other runner of your project
       has, like `riscv`, and remember it for step 4. If you will register
       this project on more than one board type, give each of those runners
       its own tag, such as `visionfive2` and `banana-pi-f3`. Check "Run
       untagged jobs" instead only if our runner is the only runner your
       project uses: otherwise other runners that take untagged jobs, such
       as GitLab's hosted runners on gitlab.com, can run jobs you meant for
       RISC-V, and ours can take jobs meant for them.
     - Leave everything else at its defaults, press Create runner, and copy
       the token it shows. It starts with `glrt-`.
2. Open [cloud-v.co/gitlab-riscv-runner](https://cloud-v.co/gitlab-riscv-runner).
   Paste your project URL and the token, pick a board, enter your email,
   and submit.
3. The page reports progress while the runner is set up on a board, which
   takes a few minutes. When your project's Runners page shows the runner
   with a green dot, it is live.
4. Push a pipeline. If you gave the runner a tag in step 1, your jobs must
   request that tag; if you chose untagged, they need nothing special.

A minimal `.gitlab-ci.yml`:

```yaml
build-and-test:
  tags: [riscv]        # drop this line if you chose "Run untagged jobs"
  script:
    - uname -m         # prints riscv64
    # the default image is Debian slim, without make or a compiler
    - apt-get update && apt-get install -y build-essential
    - make
    - make test
```

## Boards

| Board | CPU | Cores | ISA |
| --- | --- | --- | --- |
| StarFive VisionFive 2 | JH7110 1.5 GHz | 4 | RV64GC, Zba, Zbb |
| Banana Pi BPI-F3 | SpacemiT K1 1.6 GHz | 8 | RVA22, RVV 1.0 |
| Milk-V Pioneer | SG2042 2 GHz | 64 | RV64GC, XTheadVector (draft RVV 0.7.1) |
| Milk-V Jupiter 2 | SpacemiT K3 (X100) 2.15 GHz | 8 | RVA23, RVV 1.0, H |

Full hardware details are on the
[compute instances page](https://10x-engineers.github.io/riscv-ci-partners/compute_instances/).
More boards exist in the fleet and get enabled by demand, so if your project
needs something specific, ask.

## How it works

![1: In your GitLab project you create a project runner and copy its token. 2: On Cloud-V's page cloud-v.co/gitlab-riscv-runner you enter the project URL, the token and a board type; after you submit, the page shows progress. 3: Cloud-V sets up the runner on a RISC-V board of that type. 4: The runner registers with your GitLab. 5: It keeps asking your GitLab for jobs and sends back logs and results; every job runs in a fresh Docker container. Every connection between the board and your GitLab starts at the board, and your GitLab never connects to us. A self-hosted GitLab needs HTTPS from the internet, at the root of its host name, and a publicly trusted certificate. After 30 days the runner is removed from the board.](doc_images/gitlab-runner-flow.svg)

The runner you created is a project runner, so it serves your project only.
You pick the board type, and Cloud-V runs your runner on a board of that
type as a long-lived process that polls your GitLab for work, taking turns
with the runners of other projects on that board. Every job executes in a
fresh Docker container on that board. Like any runner that uses GitLab's
Docker executor with its default settings, it keeps your project's cache
and, with GitLab's default `git fetch` strategy, its checkout in Docker
volumes on the board, between jobs and also after the runner is removed.
The default job image is `riscv64/debian:trixie-slim`, and you can use any
riscv64 image instead with the ordinary `image:` keyword:

```yaml
build:
  image: riscv64/ubuntu:24.04
  script:
    - apt update && apt install -y build-essential
    - make
```

Images your jobs pull are cached on the board, so the first pull may be slow
and later ones are fast. The boards are shared machines, so be considerate
about very large images.

Runners are recycled 30 days after they go live: we remove yours from the
board, without an email. If GitLab still lists it, delete it there: its
token works until you do. To carry on, register a fresh one the same way as
the first time, with a new runner and token from step 1, since a runner
token belongs to one runner for its lifetime. It takes a few minutes, as
before.

You can stop the runner at any moment by deleting it from your project's
Runners page: it takes no more jobs. We are not told about that, though, so
the form refuses a new runner for the same project and board type until the
30 days are up. If you need one sooner, write to us.

## Secrets and shared boards

Other projects' CI runs on the same boards, so treat them as untrusted
machines: whatever a job here can read or do while it runs, assume that
someone else on the board can too. That covers every CI/CD variable in the
job's scope, since GitLab passes them all whether the job uses them or not,
and masking only hides them in job logs. It also covers the job token,
`CI_JOB_TOKEN`, which GitLab gives every job. Until the job ends, that
token has the access level of the person who started the job, for example
by pushing a commit or retrying the job. Among other things, it can push
to your project's container and package registries, change its releases,
read its Terraform state and download its secure files, and, if you
allowed Git pushes with job tokens, push to your repository. It can also
reach other projects whose Job token permissions let your project in, and
on a self-hosted GitLab it can read the code, images and packages of all
internal projects on your server. If your project, or the group it is
directly in, has a deploy token named `gitlab-deploy-token`, GitLab gives
that token to every job too, and it keeps working after the job ends,
until it expires or you revoke it. So:

- Keep valuable secrets, such as deploy keys or production tokens, out of
  jobs that run here. Give such a variable an environment scope, for
  example `production`, under your project's Settings, CI/CD, Variables,
  and add `environment: production` to every job that uses it: only jobs
  that declare that environment get the variable. GitLab Free can scope
  only project variables, so move such a secret from a group's variables
  into the project's.
- Give each of those jobs a tag our runner does not have, such as your own
  runners' tag or, on gitlab.com, `saas-linux-small-amd64` for GitLab's
  hosted runners. Our runner then needs a tag of its own, with "Run
  untagged jobs" unchecked, as step 1 says for projects that use other
  runners too.
- Run RISC-V CI in a separate project instead, such as a mirror, if a
  stolen job token or deploy token could do real harm in this one: if
  your deployments, your users or jobs that run elsewhere take images,
  packages or release files from the project, if it keeps Terraform state
  in GitLab or keys in secure files, if it lets job tokens push to its
  repository or other projects let its jobs in, or if its jobs get a
  `gitlab-deploy-token`.
- Keep the two projects apart. In your main project's Settings, CI/CD,
  Job token permissions (called Token Access before GitLab 17.2), make
  sure that only the projects and groups on the allowlist get in, and that
  neither the separate project nor a group it is in is on that list.
  Another project's allowlist can let in a whole group, so do not put the
  separate project anywhere inside a group that another project's
  allowlist names. Do not put it directly in a group that has a
  `gitlab-deploy-token` either: GitLab gives that token to the jobs of
  every project directly in the group.
- If a secret has already reached a job that ran here, replace it and
  revoke the old one.

## Self-hosted GitLab

Self-hosted GitLab works too. The registration form reads your GitLab
server's address from the project URL you paste, so a project at
`https://gitlab.yourcompany.com/team/project` works like one on gitlab.com.
Three things are required:

- Our boards must reach your GitLab server from the internet over HTTPS. As
  the diagram above shows, the runner on our board connects to your server,
  first to register and then to poll for jobs, and your server never
  connects to us.
- Paste the `https://` address you open in your browser. GitLab must sit at
  the root of its host name: a port is fine, a path such as `/gitlab` is
  not, because we take the server address from that URL.
- The certificate must come from a public certificate authority, and your
  server must send the full certificate chain. Self-signed certificates and
  certificates from a company's own authority do not work.

Our boards cannot reach a GitLab that only exists inside your VPN. In that
case, you can run the same setup on your own boards, as the last question
of the [FAQ](#faq) explains.

## One runner per board type

Each project gets one runner per board type, and its jobs on that board run
one after another; they can also wait for other projects' jobs, since
boards are shared. Different board types are independent, so a project
registered on both VisionFive 2 and Banana Pi F3 can run jobs on both at
once. Give the two runners different tags, as step 1 says, and put the
right one on each job: GitLab gives a job to any runner that has all of its
tags, so with one shared tag each job lands on whichever board asks first.
Registering the same project and board type again is refused until the
first runner's 30 days are up, even if you deleted it in GitLab.

## Troubleshooting

**The runner shows in GitLab but jobs stay pending.** Open the job. If
GitLab says it is stuck, no online runner can take it, which usually means
the tags do not match. GitLab gives a job only to a runner that has every
tag the job lists, and a job with no tags only to a runner that runs
untagged jobs. So a job meant for our runner must list our runner's tag,
spelled the same, and no tag our runner lacks, such as `docker`; if our
runner has no tag and runs untagged jobs, remove the `tags:` line instead.
On gitlab.com, a job with no tags rarely waits: GitLab's hosted x86-64
runners take it, so it may not run on RISC-V at all.

If the tags are right, the job is waiting for the board: the runners of
several projects share each board, which runs a limited number of GitLab
jobs at a time, so your job waits its turn. While the board runs other
projects' jobs, your runner does not contact GitLab, and GitLab shows a
runner as offline after two hours without contact. So after a long wait
your runner's dot turns grey, the job shows as stuck, and GitLab may fail
it. The dot turns green again by itself when the board gets to your
runner; then retry any job that GitLab failed. Do not delete the runner
for this: the form would refuse a new one for this project and board type
until the 30 days are up.

A runner that went live 31 or more days ago, though, has been recycled:
we remove runners in a daily pass once their 30 days are up, and a
removed runner never comes back. Delete it in GitLab and register a fresh
one, as described below. If a younger runner stays grey for more than a
day, write to us.

**The form reported failure or the runner never appeared.** Check that the
project URL is the address of the project's main page, copied from the
browser, and that the token is fresh. A `glrt-` token belongs to the runner
it was created with, so if an attempt failed, the clean retry is to delete
that runner in GitLab, create a new one, and register with the new token.

**Self-hosted GitLab: the form says the token or URL was rejected, or the
runner never turns green.** Our board could not register with your server.
Check the requirements under [Self-hosted GitLab](#self-hosted-gitlab): that
your GitLab's `https://` address opens from outside your network, that
GitLab is not under a path such as `/gitlab`, that no firewall blocks us,
and that your server sends the full certificate chain. A browser does not
warn about a missing intermediate certificate, but our runner fails on it:
from a Linux machine outside your network, `curl -I https://<your-gitlab>/`
must work without a certificate error.

**The runner went offline after a month.** That is the 30-day recycle: we
removed it from our board. Delete it in GitLab, then create and register a
fresh one.

**Something else.** Email cloud-v@10xengineers.ai with your project URL and
the board you picked, or ask on our
[Discord](https://discord.gg/H7EGrzV93p).

## FAQ

**Do I need a Cloud-V account?**
No. Your GitLab account and the registration form are the whole setup.

**Can several of my projects use this?**
Yes. Each project registers its own runner, since project runners belong to
one project.

**Is my code safe on shared hardware?**
Jobs run in per-job containers, but your project's cache and usually its
checkout are kept on the board, also after your runner is removed, and
other projects' CI runs on the same boards. Treat them as untrusted
machines: keep secrets out of the repository, and keep valuable ones away
from jobs that run here, as
[Secrets and shared boards](#secrets-and-shared-boards) explains.

**Can I run this stack myself?**
The workflow is open source at
[riscv-gitlab-ci-infra](https://github.com/alitariq4589/riscv-gitlab-ci-infra)
if you want to provision and manage your own boards.