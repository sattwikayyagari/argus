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
| 1 | `docker run hello-world` — where did the image come from? | | | |
| 2 | `-d` and `8088:80` — what changes, which number matters to the container? | | | |
| 3 | `curl localhost:8088` then `docker logs` — what's in the logs? | | | |
| 4 | `docker exec -it <name> sh` — is the host filesystem visible inside? | | | |
| 5 | `docker stop` then `docker ps` vs `docker ps -a` — difference? | | | |
| 6 | Same `docker run` again — resume old or new container? How to tell? | | | |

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
