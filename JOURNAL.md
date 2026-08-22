# JOURNAL — daily log + teach-backs

> Protocol (PLAN.md §1.5): every day ends with built / broke / learned / metric (if any) / next block's first task.
> R5 teach-backs: explain each block to an imaginary teammate in your own words. Can't explain it cleanly = flag it.

## Entry #0 — Saturday Aug 22, 2026 (Day 0, Block 1)

- **Built:**
- **Broke:**
- **Learned:**
- **Metric:**
- **Next block's first task:**

### Block 1 predictions (R2 — fill this table BEFORE running anything)

| # | Drill | My prediction (be specific) | What actually happened | Gap — why? |
|---|---|---|---|---|
| 1 | `docker run hello-world` — where did the image come from? | The image came from the DockerFile which we setup along with all dependencies | | |
| 2 | `-d` and `8088:80` — what changes, which number matters to the container? |Not sure about -d but maybe it is direct to direct the port and 8088:80 is the HOST:PORT. The outside world uses 8088 to connect to the container service which then connect that host port to the container port 80. So whenever we access 8088 from the outside world, docker passes it to port 80 in the container using its name internally| | |
| 3 | `curl localhost:8088` then `docker logs` — what's in the logs? |Cannot access Host | | |
| 4 | `docker exec -it <name> sh` — is the host filesystem visible inside? |No i dont think so. The docker can only access files inside its container | | |
| 5 | `docker stop` then `docker ps` vs `docker ps -a` — difference? |stops the container, docker ps shows why the container failed and ps -a shows all the hidden failures as well | | |
| 6 | Same `docker run` again — resume old or new container? How to tell? |restarts the container with the same image | | |

### Redis-death prediction (R1 drafting assignment — precise, not vague)

Dependency map (draw with arrows):

```
(your arrows here)
```

When redis dies, auth's behavior becomes — instant errors? timeouts? slowness? still-healthy-but-wrong? Pick and justify:

And gateway — breaks immediately, or only after auth is affected? Why:

### My position: should auth's `/health` go unhealthy when redis is down?

(yes / no / it-depends-on-who's-asking — and the argument)

### Teach-back (3–5 lines, own words, imaginary teammate)
