# Experiment 13 — Web Security Testing (Burp Suite)

## Aim
Explore Burp Suite — its features, vulnerability testing, and hands-on web security testing.

## Tools
Burp Suite (Community), Firefox, Docker (for a safe practice site).

## Step A — Start a practice target (Juice Shop)
```bash
sudo service docker start
sudo docker run --rm -p 3000:3000 bkimminich/juice-shop
# wait for "Server listening on port 3000"  -> site at http://localhost:3000
```
Leave this terminal running.

## Step B — Launch Burp Suite
```bash
burpsuite
```
Accept terms → **Temporary project** → **Use Burp defaults** → **Start Burp**.

## Step C — Browser setup (Firefox is most reliable in WSL)
Burp's built-in browser often fails to start in WSL. Use Firefox instead:
```bash
sudo apt install -y firefox-esr
firefox-esr &
```
1. Firefox → Settings → Network Settings → **Manual proxy**: HTTP `127.0.0.1` Port `8080`, tick "Also use for HTTPS".
2. **Important:** Firefox skips localhost by default. Open `about:config` → set **`network.proxy.allow_hijacking_localhost`** to **true** (so `localhost:3000` goes through Burp).
3. (For HTTPS sites only) visit `http://burp` → download the CA cert → import it in Firefox under Certificates → Authorities.

## Step D — Intercept (Proxy)
1. In Burp: **Proxy → Intercept** → turn **Intercept on**.
2. In Firefox, load `http://localhost:3000` and submit a login.
3. Burp pauses the request — read/edit it, then **Forward**.
4. See all traffic in **Proxy → HTTP history**.

## Step E — Repeater (replay & modify)
1. Right-click a request → **Send to Repeater**.
2. **Repeater** tab → **Send** → read the response → change a value → Send again and compare.

## Step F — Intruder (automated payloads)
1. Right-click a request → **Send to Intruder**.
2. **Positions** → Clear §, highlight one value → **Add §**.
3. **Payloads** → add a list of test values → **Start attack**.
4. Sort results by **Status** or **Length** to spot the odd one out.

## Step G — Extra tools
- **Decoder** — decode Base64 / URL / Hex.
- **Comparer** — diff two responses.

## Notes
- Active vulnerability scanning is **Burp Pro only**; Community does manual testing (Proxy, Repeater, Intruder).
- Test **only** your own local practice apps (Juice Shop, DVWA), never live third-party sites.

## Expected output
Intercepted and modified HTTP requests, a replayed request in Repeater, and an Intruder attack table — the core of hands-on web testing.
