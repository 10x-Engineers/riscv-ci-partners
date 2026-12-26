# SSH environments on RISC-V

Cloud-V gives you your own Linux environment on a real RISC-V board, free of
charge, for RISC-V and open-source development. You ask for it on the
Cloud-V website, you are **root** inside it, you log in with **your own SSH
key**, and it ends by itself after the time you chose.

## What you get

- **Your own container on a shared board.** Every person gets a Linux
  container on a real RISC-V board of the type they pick (or of another
  type the team suggests for their use; see step 4). It is not a whole
  board and not a virtual machine: other people work on the same board,
  each in their own container, and no environment can reach another.
- **Debian 13 (trixie) for riscv64**, running directly on the board's CPU
  and on the board's own Linux kernel. The board types and their
  specifications are listed in
  [Compute Instance Specifications](compute_instances.md); the request form
  shows which types are open right now, and what each one offers beyond
  plain RV64GC (its RVA profile or added extensions, and its vector
  extension).
- **root access.** Install whatever you need with `apt-get`. Already
  installed: `build-essential` (gcc, g++, make), `git`, `curl`, `wget`,
  `python3`, `tmux`, `vim-tiny`, `nano`, `less`, `iproute2`, `ping`,
  `procps` and `sudo`.
- **Resources (current defaults):** 2 GB of memory with no swap, 2 CPU
  cores' worth of CPU time, and up to 2,048 processes. Disk space is shared
  with the other people on the board and has no fixed quota, so please keep
  what you store reasonable.
- **Internet access**, outgoing only.
- **Time:** 7 or 14 days, counted from the moment your environment is
  ready. It cannot be extended: if you need a board after that, you ask
  again and your new request waits its turn like everyone else's. Please
  pick the shorter time if it is enough; others are waiting for a board too.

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
- It hangs or times out: the network you are on may block the board's port.
  Try another network, or write to us.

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

**Several environments:** you can have 2 at the same time, of different
board types. Each has its own link; "Lost your link?" sends all of them. For
a board type you already have, you can ask again only once the old
environment has ended or you released it, so copy your work to your own
computer first.

## What you can do

- Be root: install packages (`apt-get update` first), change any file, run
  any program.
- Build, test and benchmark software natively on RISC-V: compilers, Python,
  your own toolchains.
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
| Run virtual machines with **KVM**, or use the **hypervisor extension** | Some boards have the hypervisor extension (see [Compute Instance Specifications](compute_instances.md)), but only the board's kernel can use it, and programs reach it through KVM (`/dev/kvm`), which an environment never gets. QEMU without KVM (pure emulation) works, slowly. |
| Use **perf** or other tools that read hardware performance counters | They are not available inside the container. |
| Send **raw network packets** | Tools that build their own packets do not work, and `ping` may not work either. Use `curl` to test a connection. |
| Accept **incoming connections** | Your environment has no public address, and only your own ssh, through `cloudv-jump`, can connect to it. Reach your own services with `ssh -L` (see above). |
| Reach **private networks**, the board or **other environments**, or send **mail** | Connections to 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16 and 100.64.0.0/10, and to ports 25, 465 and 587, are blocked: they hang until they time out. There is no IPv6. |
| Use more than your **share** | Past the memory limit, processes are killed (there is no swap). `free`, `top` and `nproc` show the whole board, not your share: use `make -j2`, not `make -j$(nproc)`. |
| **Keep** anything after the end date | Everything is deleted at the end date, or when you release the environment, and nothing is backed up. Copy your work out in time. |
| Keep a session open through **a key change or a restart** | When you remove one of your keys, your open sessions end: reconnect with a key that is still registered. Work you started in `tmux` or with `nohup` keeps running. Programs stop when the board or its Docker restarts; your files stay. |
| Keep **secrets** you cannot afford to lose | Environments are well separated, but they share the board's kernel. Do not store important private keys or tokens there. |

Software in your environment is not updated for you. You are root, so run
`apt-get update && apt-get upgrade` whenever you want updates.

Use it for RISC-V development, as the
[Acceptable Usage Policy](https://cloud-v.co/acceptable-usage-policy) says
(for example, no crypto mining).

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
  usually shared with other people and with Cloud-V's CI runners, so do not
  keep private keys, tokens or other secrets there.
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
