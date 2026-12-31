# SSH environments on RISC-V

Cloud-V gives you your own Linux environment on a real RISC-V board, free of
charge, for RISC-V and open-source development. You ask for it on the
Cloud-V website, you are **root** inside it, you log in with **your own SSH
key**, and it ends by itself after the time you chose.

## What you get

- **Your own container on a RISC-V board.** Every person gets a Linux
  container on a real board of the type they pick (or of another type the
  team suggests for their use; see step 4). It is not a whole board and not
  a virtual machine: other people can work on the same board, each in their
  own container, and no environment can reach another.
- **Debian 13 (trixie) for riscv64**, running directly on the board's CPU
  and on the board's own Linux kernel.
- **root access.** Install whatever you need with `apt-get`. Already
  installed: `build-essential` (gcc, g++, make), `git`, `curl`, `wget`,
  `python3`, `tmux`, `vim-tiny`, `nano`, `less`, `iproute2`, `ping`,
  `procps` and `sudo`.
- **Part of the board's resources:** by default the CPU time of 2 cores and
  2 GB of memory. [Cores, memory and hardware](#cores-memory-and-hardware)
  lists the default limits and the hardware of each board type.
- **Internet access**, outgoing only.
- **Time:** 7 or 14 days, counted from the moment your environment is
  ready. It cannot be extended: if you need a board after that, you ask
  again and your new request waits its turn like everyone else's. Please
  pick the shorter time if it is enough; others are waiting for a board too.

## Cores, memory and hardware

These are the default limits of one environment:

| Resource | Limit |
|---|---|
| **CPU time** | Equal to 2 cores. Your programs can run on any core of the board, but together they cannot use more CPU time than 2 cores provide. |
| **Memory** | 2 GB, without swap. If your programs together need more, the kernel kills one of them. |
| **Processes and threads** | 2,048 |
| **Storage** | The disk of the board. There is no fixed quota, so please store only what your work needs. |

The limits can differ between board types. The request form shows the CPU
time and the memory for each type. When your environment is ready, its page
(the private link in your email) shows its own limits in the
**Specifications** box, and how many other environments can run on the same
board.

At present, a Milk-V Megrez hosts one environment at a time. A Banana Pi
BPI-F3 and a Milk-V Jupiter 2 host up to three each. We choose this number so
that all environments on a board can use their full limits at the same time.

The next table describes the whole board, not your part of it. The request
form shows which of these types accept requests at the moment.

| | Banana Pi BPI-F3 | Milk-V Megrez | Milk-V Jupiter 2 |
|---|---|---|---|
| **Processor** | SpacemiT K1 | ESWIN EIC7700X | SpacemiT K3 |
| **Cores** | 8 X60 (in order, dual issue) | 4 SiFive P550 (out of order, triple issue) | 8 X100 (out of order, quad issue) |
| **Highest clock** | 1.6 GHz | 1.8 GHz | 2.15 GHz |
| **Instruction set** | RVA22 profile | RV64GC with Zba and Zbb | RVA23 profile |
| **Vector unit** | RVV 1.0, 256-bit registers | None | RVV 1.0, 256-bit registers |
| **L1 cache per core** (instructions + data) | 32 KB + 32 KB | 32 KB + 32 KB | 64 KB + 64 KB |
| **L2 cache** | 512 KB per group of 4 cores | 256 KB per core | 4 MB per group of 4 cores |
| **L3 cache** | None | 4 MB, shared by all cores | None |
| **Memory** | 16 GB LPDDR4X | 32 GB LPDDR5 | 32 GB LPDDR5 |

The highest clock is the one that the board's firmware and kernel allow. It
can be below the chip maker's figure. The profile, the extensions and the
complete ISA string of each board are in
[Compute Instance Specifications](compute_instances.md).

The Milk-V Jupiter 2 also has eight A100 AI cores with 1024-bit vector
registers. `lscpu` lists them, but they are not enabled for environments:
your programs run on the X100 cores.

Before you run benchmarks, read
[Measuring performance](#measuring-performance).

## What you need

- An **email address** you can read.
- An **SSH key pair**. If you have none: `ssh-keygen -t ed25519`. Accepted
  types: Ed25519 (recommended), RSA of at least 2048 bits, ECDSA, and
  security keys (`sk-ssh-ed25519`, `sk-ecdsa-sha2-nistp256`). You can
  register up to 5 keys.
- An **OpenSSH client** that supports `ProxyJump` (`ssh -J`): a terminal on
  Linux or macOS, or WSL or Git Bash on Windows. On Windows without WSL you
  edit two files by hand; your page shows what goes into them.
- A **network that lets you connect out to the board's SSH port.** Your page
  shows the host and port. The port is often not 22, and some company or
  university networks block such ports.
- A few sentences on **what you will use it for**, and your agreement to the
  [Acceptable Usage Policy](https://cloud-v.co/acceptable-usage-policy).

## Getting one

![From request to deletion. Ask: fill in the form with your SSH key; an email with a link arrives. Confirm: open the link and press Confirm within 48 hours, or the request is dropped. Approval: a person at Cloud-V reads your request, with no fixed time; a request that is not approved is closed, with an email. Wait in line: oldest request first, for each board type, until your turn. Preparation: usually a minute or two; if it keeps failing you get an email and we follow up. Then an email says your environment is ready, with your private link, and your days start: 7 or 14 days, with a reminder about 24 hours before the end. There is no extending: to keep working on a board afterwards, ask again and wait your turn. At the end date, or when you release it, the environment is deleted with every file in it, and you get an email. Rarely, an environment ends earlier, for example when its board is reinstalled; we email you then too, sometimes a day later.](doc_images/ssh-environment-lifecycle.svg)

1. Open **[cloud-v.co/ssh-access](https://cloud-v.co/ssh-access)**, or use
   the SSH access request button on the Cloud-V website.
2. Fill in the form: your name, your email, optionally your organization and
   a link to your project, what you will use it for (20 to 1000
   characters), the board type, how long, and your SSH public key (the
   content of `~/.ssh/id_ed25519.pub`). Each board type shows how many
   places are free. Tick the Acceptable Usage Policy and press **Send
   request**.
3. Check your email for **"Confirm your Cloud-V SSH access request"**. Open
   its link, check that the key fingerprint it shows is yours
   (`ssh-keygen -lf ~/.ssh/id_ed25519.pub` prints it), and press **Confirm
   this request**. A request that is not confirmed within 48 hours is
   dropped. If you did not ask for it, press **This was not me - withdraw
   it**.
4. Wait for approval. A person at Cloud-V looks at every request, so this is
   not instant. The page does not change by itself when your request is
   approved, so you can close it: the email in step 5 has the link back.
   If another board type suits what you described better (for example, your
   work needs no vector unit and that type has room), the team may change
   your request to it instead of turning it down. You then get an email that
   says so, and while the request waits, its page shows both types. If the
   new type does not suit you, withdraw the request on that page (or release
   the environment there, if it is already ready), or write to the team.
   After approval your request waits for a free place on a board, and then
   your environment is prepared, which usually takes a minute or two. While
   it waits for a place or is being prepared, the page updates by itself for
   20 minutes after you open or reload it; after that, reload it.
5. You get the email **"Your Cloud-V SSH environment cv-3f9a2c1d is
   ready"** (with your environment's name) and your **private link**. Your
   days start now.

**Keep that email.** Its link opens your environment's page, in any browser,
for as long as the environment exists. Whoever has the link can manage your
environment, so do not share it. Lost it? Use
[Lost your link?](https://cloud-v.co/ssh-access/links): enter your email
address, and the links are sent to it again.

## Connecting

Your page has a **Connect** box.

**The first time,** paste the block from that box once into a terminal on
your own computer (Linux, macOS, WSL or Git Bash). It adds an entry for your
environment to `~/.ssh/config` and its host keys to `~/.ssh/known_hosts`. On
Windows without WSL, open **Edit the two files by hand instead** on the page.

**Every time:**

```bash
ssh cv-3f9a2c1d
```

You are root in your environment. The page also shows a one-line command
that works without the pasted block, of this form:

```bash
ssh -o HostKeyAlias=cv-3f9a2c1d -J cloudv-jump@<host>:<port> root@<address>
```

How it works: your connection first reaches the board's SSH port as
`cloudv-jump`. That account has no shell on the board; it can only pass your
connection on to your own environment, and only for the keys you registered.
Inside that connection your ssh then logs in to your environment's own SSH
server as root, so the session is encrypted all the way from your computer
to your environment.

![Hop 1: your ssh connects to the board's SSH port, the host and port shown on your page, as cloudv-jump, an account with no shell that lets only your registered keys through, and only to your own environment. Hop 2 runs inside hop 1: your ssh logs in to your environment's own SSH server as root, encrypted end to end. Your environment sits on a private network on the board next to other people's environments, which it cannot reach. Allowed: out to the internet over IPv4, through the board; in, only your own ssh through cloudv-jump, and you reach services you run there with ssh -L. Blocked: the board, other environments, private networks and mail ports 25, 465 and 587; nothing else can connect in, and there is no IPv6.](doc_images/ssh-environment-connection.svg)

**Copying files** works through the same name:

```bash
scp results.tar.gz cv-3f9a2c1d:
scp cv-3f9a2c1d:results.tar.gz .
sftp cv-3f9a2c1d
```

For `rsync`, install it inside first: `apt-get install rsync`.

**A web app or notebook inside your environment:** forward its port over
SSH, then open `http://localhost:8888` on your own computer:

```bash
ssh -L 8888:localhost:8888 cv-3f9a2c1d
```

**Editors:** Microsoft's VS Code Remote - SSH does not support riscv64
machines. Use [VSCodium](https://vscodium.com/) with the **Open Remote -
SSH** extension (by jeanp413) and pick `cv-3f9a2c1d` from your SSH config.
`vim` and `nano` are installed inside.

**If it does not connect:**

- Your key is not in the default place: run `ssh-add ~/.ssh/<your key>`
  first.
- `ssh -v cv-3f9a2c1d` shows where the connection stops.
- It hangs or times out: look at your page first. If your board is offline,
  the page says so (see [Managing your
  environment](#managing-your-environment)). Otherwise the network you are on
  may block the board's port. Try another network, or write to us.

**"Too many authentication failures":** your ssh offered many other keys
first (for example from an agent) and was stopped before it reached the
right one. Tell it which key to use. Add these two lines to your
environment's entry in `~/.ssh/config`, below its `Host cv-3f9a2c1d` line:

```
  IdentityFile ~/.ssh/<your key>
  IdentitiesOnly yes
```

and these three once at the end of the same file, for the hop through the
board:

```
Match user cloudv-jump
  IdentityFile ~/.ssh/<your key>
  IdentitiesOnly yes
```

## Managing your environment

Everything is on your page, the link in your email:

- **Time:** the end date. About 24 hours before the end you get a reminder
  email. Environments cannot be extended, so that everybody who is waiting
  gets a turn.
- **SSH keys:** the fingerprints of the keys that get in, and **Replace
  keys** to change them (up to 5; what you paste replaces all of them). New
  keys usually work within a minute or two; until then the old ones still
  work. If you remove a key, your open sessions end at that moment. Keys you
  add to `~/.ssh/authorized_keys` inside the environment do
  not get you in from outside: add them on your page.
- **Release:** deletes the environment with every file in it. This cannot be
  undone.

**At the end date** the environment is deleted with everything in it, and
you get an email. You can ask for a new one at any time: it gets a new name
and a new link, and you confirm your email, wait for approval and wait your
turn in line again, like any new request.
Rarely, an environment ends earlier, for example when its board is
reinstalled or the Cloud-V team has to remove it. You get an email then
too, though after a reinstall it can take a day or so to arrive.

**If your board goes offline:** boards fail now and then, and some faults take
days to repair. Your page says when your board does not answer our checks.
After about two hours you also get an email, and you can choose:

- **Wait for the board.** There is nothing to do: you get an email when it is
  back. In most cases your environment and its files are then available again,
  but we cannot guarantee it. The end date stays the same.
- **Continue on another board** of the same type, if one is online. On your
  page, press **Continue on another board**. You get a new environment for the
  days that were left when your board went offline, but at most 14. It starts
  empty and has a new name, so you set up the connection once more. The link
  to your page stays the same. The environment on the offline board is deleted
  as soon as that board answers again, with the files in it.

Your files are on that one board only, and we keep no copies. Copy results that
you need to your own computer while you work, not only at the end.

**What we record:** to operate the shared boards and to detect misuse, we
record the time, IP address and key of each login, when the connection ends
and when a terminal was last used, how much processor time, memory, disk space
and network your environment uses and how many processes it runs, and the names
of the programs that use the most resources (this can be the name of a script
of your own). We do not record command lines, terminal input or the contents of
files. Only the administrators of Cloud-V can see these records. For how long
we keep them, see section 7.3 of the
[Acceptable Usage Policy](https://cloud-v.co/acceptable-usage-policy).

**Several environments:** you can have 2 at the same time, of different
board types. Each has its own link; "Lost your link?" sends all of them. For
a board type you already have, you can ask again only once the old
environment has ended or you released it, so copy your work to your own
computer first.

## What you can do

- Be root: install packages (`apt-get update` first), change any file, run
  any program.
- Build, test and benchmark software natively on RISC-V: compilers, Python,
  your own toolchains. For benchmarks, see
  [Measuring performance](#measuring-performance).
- Use the internet: package mirrors, `git` over HTTPS or SSH, downloads.
- Keep long jobs running while you are disconnected: start them in `tmux`
  or with `nohup`.
- Run servers for yourself and reach them with `ssh -L`.

## What you cannot do

Your environment is an **unprivileged container**. You are root inside it,
but that root has no power over the board or over anybody else's
environment. In practice:

| You cannot | Why, and what to do instead |
|---|---|
| Run **Docker**, Podman or any other container engine inside | A container engine needs privileges (mounting file systems, creating namespaces and control groups, changing the firewall) that would also open the board and everybody else's environment. Docker works in Cloud-V's GitHub runners: see [Using Docker in your jobs](setting_up_github_runner.md#using-docker-in-your-jobs). |
| Use **systemd** (`systemctl`) | Only the SSH server is started. Start your own services by hand, for example in `tmux`. |
| Get onto the **board itself**, use its **hardware** (GPU, NPU, GPIO, serial, USB) or load **kernel modules** | Your environment has no hardware devices and runs on the board's kernel, which it cannot change. It also cannot reboot, change kernel settings (`sysctl`), set the clock or mount file systems. |
| Use the **A100 AI cores** of the Milk-V Jupiter 2 | They are not enabled for environments. Your programs run on its eight X100 cores. |
| Run virtual machines with **KVM**, or use the **hypervisor extension** | Some boards have the hypervisor extension (see [Compute Instance Specifications](compute_instances.md)), but only the board's kernel can use it, and programs reach it through KVM (`/dev/kvm`), which an environment never gets. QEMU without KVM (pure emulation) works, slowly. |
| Use **perf** or other tools that read hardware performance counters | They are not available inside the container. See [Measuring performance](#measuring-performance). |
| Send **raw network packets** | Tools that build their own packets do not work, and `ping` may not work either. Use `curl` to test a connection. |
| Accept **incoming connections** | Your environment has no public address, and only your own ssh, through `cloudv-jump`, can connect to it. Reach your own services with `ssh -L` (see above). |
| Reach **private networks**, the board or **other environments**, or send **mail** | Connections to 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16 and 100.64.0.0/10, and to ports 25, 465 and 587, are blocked: they hang until they time out. There is no IPv6. |
| Use more than your **limits** | Past the memory limit, processes are killed (there is no swap). `free`, `top` and `nproc` show the whole board, not your limits: use `make -j2`, not `make -j$(nproc)`. See [Cores, memory and hardware](#cores-memory-and-hardware). |
| **Keep** anything after the end date | Everything is deleted at the end date, or when you release the environment, and nothing is backed up. Copy your work out in time. |
| Keep a session open through **a key change or a restart** | When you remove one of your keys, your open sessions end: reconnect with a key that is still registered. Work you started in `tmux` or with `nohup` keeps running. Programs stop when the board or its Docker restarts; your files stay. |
| Keep **secrets** you cannot afford to lose | Environments are well separated, but they share the board's kernel. Do not store important private keys or tokens there. |

Software in your environment is not updated for you. You are root, so run
`apt-get update && apt-get upgrade` whenever you want updates.

Use it for RISC-V development, as the
[Acceptable Usage Policy](https://cloud-v.co/acceptable-usage-policy) says
(for example, no crypto mining).

## Measuring performance

An environment is well suited to comparing implementations, compilers and
compiler options on real RISC-V hardware. It is only a part of a board,
however, so the following points decide whether your results are reliable.

**Keep at most 2 threads busy.** `nproc` and `lscpu` show the cores of the
board, not your limit, and many programs start one thread or process for each
of them, for example OpenMP programs and Python's `multiprocessing`. If your
programs use more CPU time than your limit, the kernel pauses them for part of
every 100 ms, and the measured times become too long. Set the number yourself,
in Python for example with `multiprocessing.Pool(2)`, and for OpenMP with:

```bash
OMP_NUM_THREADS=2 ./benchmark
```

**Check that your programs were not paused.** Compare these two counters
before and after a run:

```bash
grep throttled /sys/fs/cgroup/cpu.stat
```

`nr_throttled` counts the intervals of 100 ms in which your programs were
paused, and `throttled_usec` is the total length of these pauses in
microseconds, added up over the cores. Two busy threads use exactly your
limit, so short pauses are normal. If `throttled_usec` increases by more than
about 1% of the run time, the run exceeded the limit, and its times are too
long.

**Check how busy the board is.** If other environments can run on your board,
their work uses the same caches, memory bandwidth and disk. `uptime` shows
the load of the whole board, not only yours. Start when it is low, repeat
every measurement, and report the variation as well as the median.

**Check the clock.** The kernel can run the cores below their highest clock.
If the board reports its current clock, `lscpu` shows it as a percentage of
the highest one, in the line **CPU(s) scaling MHz**. On the Milk-V Jupiter 2,
this line appears twice, first for the A100 cores. Read the second one, below
**spacemit,x100**.

**Compile for the processor.** The compiler and the packages of Debian target
plain RV64GC. By default, the compiler therefore generates neither vector
instructions nor the additional bit-manipulation instructions. Libraries with
hand-written code for these instructions, such as OpenSSL and dav1d, are
different: they can select it at run time. Find out which code your program
used, and report it. With the GCC version of Debian 13:

```bash
# Banana Pi BPI-F3 and Milk-V Jupiter 2 (vector unit)
gcc -O3 -march=rv64gcv_zba_zbb_zbs -o benchmark benchmark.c

# Milk-V Megrez (no vector unit)
gcc -O3 -march=rv64gc_zba_zbb -o benchmark benchmark.c
```

This version does not accept profile names such as `-march=rva22u64`.

**Measure time, not cycles.** `perf` and other tools that read hardware
performance counters are not available. A program that reads the cycle counter
directly (`rdcycle`) can stop with an illegal-instruction error, because
current Linux kernels do not permit it by default. Use `clock_gettime()`
instead, and repeat the measured code until it runs for at least a few
milliseconds: the clock advances in steps of 1 microsecond on the Milk-V
Megrez and of about 42 nanoseconds on the Banana Pi BPI-F3 and the Milk-V
Jupiter 2.

**State the conditions with your results:** the board type and its processor,
your limits (for example, the CPU time of 2 cores and 2 GB of memory), the
number of other environments that can run on the board, the kernel
(`uname -r`), the compiler version and options, the number of threads, and the
number of runs.

**If you need a whole board,** for example to use all cores or to measure the
memory bandwidth, tell us through the
[contact form](https://cloud-v.co/contact) (choose **Direct SSH Access**) or
on [Discord](https://discord.gg/H7EGrzV93p). Describe what you want to
measure, the board type, the time you need, and whether you need hardware
performance counters. If the work requires it and a board is available, we can
assign one to you alone for a limited period.
[Direct access to a board](#direct-access-to-a-board) explains how it differs
from an environment.

## Direct access to a board

If the request form does not work for you, or you need something it does
not offer (a login on the board itself instead of a container, more time,
or other boards), ask for direct access: use the
[contact form](https://cloud-v.co/contact) and choose **Direct SSH Access**.
A person at Cloud-V reads your request and answers by email. If we can give
you access, the email has your login details, for example
`ssh -p <port> <user>@<host>`. We pick a suitable board with you; the
boards are described in
[Compute Instance Specifications](compute_instances.md). No answer within a
few days? Write to **cloud-v@10xengineers.ai**.

Direct access is different from an SSH environment:

- You log in to the board's own Linux, not to a container. The board is
  usually shared with other people and with Cloud-V's CI runners, unless we
  assigned it to you alone. Do not keep private keys, tokens or other secrets
  there.
- You are a normal user: there is no root and no `sudo`. Build what you need
  from source in your home directory, for example with
  `./configure --prefix=$HOME/.local`. If you need a system package, ask
  us to install it.
- Common development tools are already installed, among them gcc, g++,
  clang, make, cmake, git, Python 3, gdb, vim and tmux.

**Editors:** VSCodium with the **Open Remote - SSH** extension (by
jeanp413) works here too: run **Remote-SSH: Connect to Host...** from the
command palette (`Ctrl+Shift+P`) and enter `<user>@<host>:<port>`, with the
values from our email.

## Getting help

Write to **cloud-v@10xengineers.ai** and mention your environment's name
(such as `cv-3f9a2c1d`), or ask on
[Discord](https://discord.gg/H7EGrzV93p).

If the request form does not work for you, or you need something it does
not offer, see [Direct access to a board](#direct-access-to-a-board).
