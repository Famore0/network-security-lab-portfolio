# Week 7 - Penetration Testing

## Setup and running

I completed these exercises on Windows using Python 3.13.17 and Nmap 7.993, the Python examples follow the Week 7 worksheet.

The domain and HTTP-header examples require internet access, both port-scanning examples target `127.0.0.1`, my own computer.

Install the Nmap Windows application(https://nmap.org/download.html), including Npcap, and ensure `nmap --version` works in PowerShell. The `python-nmap` package requires the separate Nmap application.

From the `week-07` folder, prepare the Python environment using uv:

```powershell
uv python install 3.13
uv venv --python 3.13 --seed .venv
$pythonExe = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $pythonExe -m pip install -r requirements.txt
```

Run the worksheet examples:

```powershell
& $pythonExe .\domain_lookup.py
& $pythonExe .\http_headers.py
& $pythonExe .\port_scanner.py
& $pythonExe .\nmap_scan.py
```

The `evidence/` folder contains my recorded outputs. DNS answers, HTTP headers, API availability and local port states may differ between runs.

## Section 1 - Public domain information

I ran the worksheet's `get_domain_info` example against `python.com`. It uses `socket.gethostbyname` to resolve the domain, then requests information about the resulting IP address from ipapi.co.

Both attempts resolved the domain to `208.122.213.154`, but printed `Could not fetch WHOIS data.` Neither attempt produced organisation, city or country information.

The recorded outputs are:

- `evidence/domain-lookup.txt`
- `evidence/domain-lookup-retry.txt`

This message means the API returned a status other than HTTP 200. The example does not display the status code or response body, so the precise cause cannot be established from these results.

The DNS lookup succeeded independently of the metadata request. This demonstrates that gathering information through an external API depends on that service accepting and answering the request.

Although the worksheet describes this as WHOIS, the example requests IP organisation and location information rather than domain registration records.

## Section 2 - HTTP header inspection

I ran the worksheet's `black_box_recon` example against `http://python.com`. It sends a HEAD request and displays the `Server` and `Content-Type` response headers. The results are saved in `evidence/http-headers.txt`.

The response advertised `Server: Caddy`. The script printed `Content-Type: Unknown`, meaning that header was absent from the response received.

A Server header provides an initial clue, but it can be omitted, altered or supplied by an intermediary. This result does not independently verify the underlying server software or identify a vulnerability.

The example uses `requests.head` without enabling redirects, so it inspects the initial response rather than following any redirect to a final page.

The worksheet's `known_info` dictionary is not used by the function. Its Apache version and CVE text therefore represent no verified findings from this exercise.

## Section 3 - Localhost port scanning

I ran the worksheet's socket-based port scanner against `127.0.0.1`, which refers to my own computer. It attempted TCP connections to ports 80, 443, 22 and 8080, using a one-second timeout for each attempt.

The output in `evidence/port-scan.txt` was:

```text
Open ports on 127.0.0.1: []
```

No connection attempt returned the success code `0`, so the script reported an empty list. This does not distinguish between refused connections, timeouts or other connection errors, because the example only records successful attempts.

The result applies to these four ports on the loopback address at the time of testing. It does not establish that every port is closed or that the computer is secure.

This exercise demonstrates basic service discovery. A successful connection would indicate a reachable TCP listener, but would not by itself identify its software or establish a vulnerability.

## Section 4 - Nmap through Python

I ran the worksheet's `python-nmap` example using Nmap 7.993. The final function call scanned TCP ports 1–10 on `127.0.0.1` with `-sV`, requesting service/version detection.

The output in `evidence/nmap-scan.txt` identified localhost as up and reported all ten ports as closed. A closed TCP port indicates that the host responded but no application was accepting connections on that port at the time of the scan.

Some entries displayed service names, including `tcpmux`, `echo` and `discard`. These labels can come from Nmap's database of conventional port assignments. Since the ports were closed and no versions were reported, they do not establish that those services were running.

The earlier socket exercise tested ports 80, 443, 22 and 8080, so the two exercises covered different port selections. Neither result establishes the state of every port or the overall security of the computer.

The scan was restricted to my own computer's loopback address.

## Reflection

These exercises demonstrated that reconnaissance findings require careful interpretation. DNS resolution succeeded even though the external IP-information request failed, the example did not display the HTTP status code, which limited diagnosis of that failure.

The Caddy header provided a server-identification clue without independently verifying the underlying software, similarly, Nmap displayed conventional service names beside closed ports; those names did not establish that the services were running.

The socket scanner recorded successful connections, while Nmap provided explicit port states. However, the exercises tested different port selections, so their results were not a direct comparison of identical scans, neither exercise established the security of the whole computer.

Following the worksheet also highlighted the distinction between discovering information and confirming a vulnerability. The unused Apache and CVE text in `known_info` was not evidence of a finding.