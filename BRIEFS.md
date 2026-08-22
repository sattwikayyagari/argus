# Concept Briefs — working file

> Protocol (PLAN.md §2): brief before build. Briefs land here so ANY session can pick up where we left off.
> **Current position: Saturday, Block 1 (pre-drills).**

## Brief #1 — Docker, and why the toy stack is shaped the way it is (Saturday AM)

**The three objects you'll manipulate all month:**

- **Image** — a frozen filesystem snapshot plus a startup command. Built once from a Dockerfile, read-only. Think: a class definition.
- **Container** — a running instance of an image: isolated processes with their own filesystem layered on top. Same image can run as many containers. Think: object instances. Restarting a container resets its filesystem to the image — which is exactly why the agent's "restart the service" action is a real fix for some failures and a useless one for others.
- **Volume** — storage Docker manages *outside* any container's lifecycle. Containers are ephemeral by design; anything that must survive (databases, indexes) goes in a volume. Week 2 has a drill where you forget this on Qdrant and lose your index.

The isolation magic, one sentence: **namespaces** control what a process can *see* (its own network, filesystem, process list) and **cgroups** control how much CPU/RAM it may *use*. You'll abuse both this month — `docker update --cpus` on a service is literally editing its cgroup in real time. That's Sunday's "slow but alive" incident.

**Networking, the #1 beginner trap.** Containers you run together get a private network where they reach each other **by name** (Docker runs a DNS for you). Ports published with `-p` are for *you*, outside looking in. So: inside the network, `http://auth:8000`; from your shell, `http://localhost:<published-port>`. Mixing these up is the classic "connection refused" afternoon.

**Two different "health" signals — you'll design both:**
- *App-level `/health` endpoint:* HTTP the app serves; anything can curl it — including the agent's `get_health` tool. **You** decide what it means: "I'm alive" or "me and my dependencies work"? (Industry debate: liveness vs. readiness — take a position.)
- *Docker healthcheck:* a command Docker runs *inside* the container on a schedule; the result shows in `docker ps` as healthy/unhealthy. Cheap for tools to read.

**Logs:** containers must log to **stdout**; Docker captures, `docker logs` retrieves. We emit JSON-lines (one JSON object per line) so the agent's `read_logs` tool can parse them. Never log to files inside a container — ephemeral filesystem, and Docker already owns stdout collection.

**Why a toy stack at all — the alternatives:**

| Option | For | Against |
|---|---|---|
| One monolith with a "break me" flag | Simplest | No network hops, no dependency graph, no cascades — pages trivial, eval fixtures worthless |
| A real demo microservices suite | Realistic | 10+ containers, heavy RAM next to TrueForge, failures not controllable by us |
| **Ours: 3 tiny self-written services + redis** | Deterministic, cheap, every line ours to shape | Not "real production" |

We picked determinism over realism because this stack's job is to be a **repeatable diagnosis target** — same failure, replayable on demand, for demos *and* evals. (DECISIONS.md entry later today.)

**The shape:** `gateway` (entry, forwards to the others) → `payments` and `auth`; `auth` uses `redis` (sessions/cache). That one edge — auth→redis — exists so a single kill cascades visibly.

---

## Block 1 — hands-on, with predictions FIRST (R2: write each prediction down before running)

Setup: `mkdir -p ~/scratch/toy-prod`. Journal: `~/projects/mission-control/JOURNAL.md`.

1. `docker run hello-world` — where did this image come from, given you never built it?
2. `docker run -d -p 8088:80 nginx` — *predict:* what does `-d` change about your terminal? What is `8088:80` doing, and which of the two numbers matters to the container itself?
3. `curl localhost:8088` — then `docker logs <name>` — predict what the logs contain before looking.
4. `docker exec -it <name> sh` — you're now *inside* it (`ls /`, `cat /etc/os-release`). *Predict:* is the host's filesystem visible in here? Why not?
5. `docker stop <name>`, then `docker ps` — *predict:* is it listed? Then `docker ps -a` — what's the difference between the two lists?
6. `docker run -d -p 8088:80 nginx` again — *predict:* did you resume the old container or start a new one? How could you tell? Then `docker rm` both.

**Drafting assignment (R1 — your version before any code exists):** sketch the dependency map of the four services as arrows, then write your prediction *precisely*: when redis dies, what does auth's behavior become — instant errors? timeouts? slowness? still-healthy-but-wrong? And gateway — immediately or only after auth is affected? Vague answers can't be wrong; that's the problem with them.

## Checkpoint — come back with

1. The six predictions vs. what actually happened (especially 2, 5, 6).
2. Your redis-death prediction, precise.
3. Your position on the healthcheck debate (should auth's `/health` go unhealthy when redis is down — yes/no/it-depends-on-who's-asking).
4. JOURNAL.md entry #1.

Then: I hand you the service contract and you write `payments` yourself (if FastAPI is brand new, we pair-program the first one — leniency dial — then you fly solo on the other two).

## Weekend shape (context)

- **Sat AM:** this brief + Block 1 + build the toy stack in `~/scratch/toy-prod` (recreated as repo PRs Monday).
- **Sat PM:** Brief #2 (tool loop) → raw agent loop wired to the toy stack's `/health` endpoints.
- **Sun AM:** chaos/scenario runner (you design the fixture schema).
- **Sun PM:** TrueForge hello-agent, draft 3 scenario stories + 5 runbooks, re-read hackathon rules, JOURNAL + DECISIONS.
