# Week 5 - Web Security

## Setup and scope

I used Google Colab with Python 3.13.18 and installed Wapiti 3.3.5. Wapiti is a black-box web scanner: it explores the deployed application and tests inputs without needing its source code. I created my own Google Gruyere training instance and restricted the scan to that instance's URL folder.

The notebook (Week_5_Web_Security.ipynb) contains the executed installation, scan and report-download cells. To reproduce the exercise, open it in Colab, run the installation cell and create a fresh instance through Gruyere's start page(https://google-gruyere.appspot.com/start). Enter your own full instance URL when the scan cell prompts for it. 

## Scan configuration

The command used was:

```python
target = input("Paste your full Gruyere instance URL: ").strip().rstrip("/") + "/"

!wapiti -u "{target}" --scope folder -m xss,sql --tasks 1 --max-scan-time 300 --max-attack-time 120 -f html -o gruyere_report --log scan.log
```

The trailing slash and folder scope keep the target within the instance path. I selected the XSS and SQL injection modules, one concurrent task, a 300-second scan limit and a 120-second limit per attack module. The limits bound this initial scan rather than providing exhaustive coverage, the scan log(evidence/scan.log) records the requests and findings.

## Findings and browser verification

Wapiti reported five URLs/forms discovered and one reflected XSS finding. The completed HTML report(evidence/gruyere_report/google-gruyere.appspot.com_12042026_1544.html) records the affected page and request. To view it with its formatting, download and extract the Week 5 folder, then open that HTML file in a browser. Its CSS, JavaScript and logo are included beside it.

| Check | Result | Interpretation |
| --- | --- | --- |
| Reflected XSS | One finding in `snippets.gtl`, through `uid` | Confirmed using the browser popup test below |
| SQL injection | No findings reported by the selected SQL module | No finding in this scan; this does not prove SQL injection is absent |

I opened the reported URL in Chrome using the same payload from the report:

```html
<ScRiPt>alert('wizc2oa8zn')</sCrIpT>
```

The browser displayed an alert containing `wizc2oa8zn`. The manual check record (evidence/manual-validation.txt) describes the request and result. The screenshot shows both the affected instance URL and the popup:

![Browser confirmation of reflected XSS in the uid parameter](evidence/xss-confirmation.png)

This confirms that the supplied input executed as JavaScript in the training site's browser context. The test demonstrated a popup only; it did not test data theft, account takeover or a server-side fix, in a real application, executing attacker-controlled script could allow page manipulation or actions in a user's browser context.

## Suggested mitigation

Use template auto-escaping or output encoding appropriate to the context where the value is inserted, so user input is treated as data. Validate `uid` against its expected format as an additional check, if user-authored HTML is required, use a maintained HTML sanitiser. A restrictive Content Security Policy can add protection but should not replace correct output handling. These are proposed measures; I did not modify or retest a patched Gruyere server.

## Limitations and reflection

Only the `xss` and `sql` modules were selected, and the scan covered a small set of discovered pages without deliberately configured login credentials. The report's other zero-count categories do not establish that those vulnerability types were tested, scanner coverage depends on discovery, authentication, selected modules and time limits.

The browser check made the scanner finding more convincing by showing actual script execution. The main lesson was to review and validate findings rather than treating the report as a complete security assessment, a useful next step would be to apply output encoding in a local application and repeat the same request to verify that the payload is displayed safely or rejected.

