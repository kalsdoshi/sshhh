# Experiment 1 — Footprinting & Reconnaissance

## Aim
Perform footprinting on a target organization using search engines, web services, and social networking sites to gather publicly available information.

## Tools
`whois`, `nslookup`/`dig`, `theHarvester`, `sublist3r`, Shodan, Google dorks.

## Steps

**1. WHOIS lookup** — find who owns the domain.
```bash
whois example.com
```

**2. DNS enumeration** — resolve the domain and find its servers.
```bash
nslookup example.com                 # IP address
nslookup -type=MX example.com        # mail servers
nslookup -type=NS example.com        # name servers
dig example.com ANY                  # all records at once
dig -x 93.184.216.34                 # reverse lookup (IP -> name)
```

**3. Google dorking** — type these into a search engine:
```
site:example.com filetype:pdf        # exposed documents
site:example.com inurl:login         # login pages
intext:"@example.com"                # email addresses
```

**4. Harvest emails/subdomains with theHarvester**
```bash
theHarvester -d example.com -b bing,duckduckgo -l 200
```

**5. Enumerate subdomains**
```bash
sublist3r -d example.com -o subdomains.txt
```

**6. Document everything** — domains, IPs, emails, name servers, employees, technologies.

## What the commands do
- `whois example.com` — looks up the domain's registration record (owner, dates, name servers).
- `dig example.com ANY` — pulls all DNS record types in one query.
- `theHarvester -d <domain> -b <source> -l <n>` — harvests emails/subdomains/hosts from a source, limited to n results.
- `sublist3r -d <domain> -o <file>` — finds subdomains and saves them.

## Expected output
A recon report listing the target's domains/subdomains, IP ranges, mail & name servers, exposed documents, email format, and technologies in use.
