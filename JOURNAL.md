# JOURNAL — daily log + teach-backs

> Protocol (PLAN.md §1.5): every day ends with built / broke / learned / metric (if any) / next block's first task.
> R5 teach-backs: explain each block to an imaginary teammate in your own words. Can't explain it cleanly = flag it.

## Entry #0 — Saturday Aug 22, 2026 (Day 0, Block 1)

> (Day 0: ran various docker drill commands — the table below is the log, no separate entry fields.)

### Block 1 predictions (R2 — fill this table BEFORE running anything)

| # | Drill | My prediction (be specific) | What actually happened | Gap — why? |
|---|---|---|---|---|
| 1 | `docker run hello-world` — where did the image come from? | The image came from the DockerFile which we setup along with all dependencies |The docker client reached out to docker daemon which pulled the hello world image from docker hub and ran it and showed it to client |I did not think hello-world was a image. I simply thought it ran the function hello world in some container. I found out we can get the docker image from either the hub, from the dockerfile we create or form cache |
| 2 | `-d` and `8088:80` — what changes, which number matters to the container? |Not sure about -d but maybe it is direct to direct the port and 8088:80 is the HOST:PORT. The outside world uses 8088 to connect to the container service which then connect that host port to the container port 80. So whenever we access 8088 from the outside world, docker passes it to port 80 in the container using its name internally|-d was not clear in the terminal response |I found out that it means detached so the terminal is not blocked while the docker container runs. Also there is no internal name usage here as we published ports. Naming usage only happens when it is container-container |
| 3 | `curl localhost:8088` then `docker logs` — what's in the logs? |Cannot access Host |Showed the response html and shows everystep that has happened |I think since we published the port 80 to outside 8088, when we do localhost:8088 from outside, even docker can understand it and run it and the logs display the steps that have been sent to stdout by the app. Docker catches them and displays in the logs |
| 4 | `docker exec -it <name> sh` — is the host filesystem visible inside? |No i dont think so. The docker can only access files inside its container |No — only the container's own files were visible (its own `/`, its own `/etc/os-release`) | Since we are exec it on the container because of namespace, we cannot access the host's files |
| 5 | `docker stop` then `docker ps` vs `docker ps -a` — difference? |stops the container, docker ps shows why the container failed and ps -a shows all the hidden failures as well |stops the container by passing name of the container, docker ps shows the headers of the container and docker ps -a shows the headers along with the containers which are activef and inactive and their info |Found out a container once created can only be exited bia docker stop but to remove that container we have to do docker rm |
| 6 | Same `docker run` again — resume old or new container? How to tell? |restarts the container with the same image |Started a new container with new name |It would start a fresh container with the same image but any changes made before don't carry over |

### The redis bet (place it now — we settle it for real when we kill redis this afternoon)

**1. The map — four boxes, three arrows** *(corrected: payments and auth are siblings — gateway calls both; auth does NOT call payments)*:

```
gateway -> payments
gateway -> auth -> redis
```
**2. The bet — pick ONE, one sentence why:**
The moment redis dies, auth's calls to redis will:
- (a) fail instantly with connection errors
- (b) hang, then fail after a timeout
- (c) get slower but still succeed
- (d) keep working, but with wrong/stale data

My pick: _a_____  Why: _because this edge is very relevant without which we cannot see if the user logged in is correct or not. So multiple services depend on it and once it fails, we simply get connection errors. If it was payments which has no dependency on other servies, it won't give connection errors. it just fails_____

**3. Gateway — one sentence:**
The instant redis dies (no user request yet), the gateway is: **already broken** / **fine until a request needs auth**? fine until a request needs auth

**4. `/health` stance — one sentence:**
When redis is down, auth's `/health` should report unhealthy: **yes** / **no** / **depends who's asking**? depends who's asking because if the users are already cached then it won't fail until a new user logs in
