# Week 1 - Foundations of Computer Security

## Section 1 - Applying the CIA triad

### Aim

Apply confidentiality, integrity and availability to the six incidents in the Week 1 workshop. Identify the primary security impact of each incident, then examine the primary and secondary impacts of one case in more detail.

### The three principles

- **Confidentiality** protects information against unauthorised access and disclosure.
- **Integrity** protects information and systems against unauthorised modification or destruction.
- **Availability** ensures authorised users can access information and services when needed.

### Incident comparison

The classifications below are my analysis of the incident descriptions and supporting sources. An incident can affect several principles, so the primary classification reflects the impact being examined.

| Incident | Primary principle | Justification |

| Equifax data breach, 2017 | Confidentiality | Personal information belonging to approximately 147 million people was exposed. The primary failure was the disclosure of information to unauthorised parties. [1] |

| Stuxnet | Integrity | The workshop describes malicious changes to industrial control behaviour. Compromising the correctness of control instructions undermines the integrity of the process being controlled. ENISA also describes attacker control of affected systems. [2] |

| Dyn DNS DDoS attack, 2016 | Availability | Botnet traffic disrupted Dyn's DNS service, making dependent websites inaccessible or intermittently accessible. Legitimate users lost reliable access to services. [3] |

| Colonial Pipeline ransomware attack, 2021 | Availability | The company shut down pipeline operations in response to ransomware. The resulting interruption to fuel delivery makes availability the primary operational impact. [4] |

| MOVEit attacks, 2023 | Confidentiality | Attackers exploited a SQL injection vulnerability and used a web shell to steal data. Disclosure of sensitive information is the primary impact. Installing the web shell also compromised system integrity. [5] |

| SolarWinds supply chain attack, 2020 | Integrity of the software supply chain | Malicious code was inserted into versions of the Orion platform. This compromised the trustworthiness of software supplied to customers and enabled unauthorised access to their networks, creating further confidentiality risks. [6] |

For SolarWinds, confidentiality is also a defensible primary classification when examining the subsequent espionage, my classification focuses on the initial corruption of trusted software described in the workshop.

### Detailed case analysis - Dyn DNS DDoS attack

#### Primary impact and justification

Availability was the primary principle affected. On 21 October 2016, DDoS traffic disrupted Dyn's DNS infrastructure. The Department of Justice describes dependent websites becoming inaccessible or intermittently accessible for several hours, this directly undermined reliable access for legitimate users. [3]

DNS resolves domain names to IP addresses. Disruption to this dependency can prevent users reaching a website even while its own server is running. My analysis is that security assessments should therefore include the availability of supporting infrastructure.

#### Secondary impacts

Mirai infected connected devices and recruited them into the attacking botnet. [3] I interpret unauthorised malware execution and control of those devices as a secondary integrity compromise. This affects the devices used to deliver the attack. A separate confidentiality finding about Dyn or its customers would require evidence of unauthorised information disclosure.

### Reflection

The comparison shows why an incident should be classified by its mechanism and consequences. The MOVEit case illustrates how a group associated with ransomware can cause a major confidentiality failure through data theft. SolarWinds shows how an integrity failure in a supplier can create confidentiality risks for customers.

The Dyn case also highlights the importance of defining the system under analysis. Availability was the main impact on the affected services, while compromised botnet devices experienced unauthorised control. Using the CIA triad is more useful when the explanation identifies the affected asset and justifies the classification with evidence.

### Sources

The exercise and incident selection follow **NSSec_W01_Workshop.pdf**, pages 3-4, the following sources support the incident facts. The CIA classifications and secondary-impact interpretations are my personal analysis. 

1. Federal Trade Commission. [Equifax Data Breach Settlement](https://www.ftc.gov/enforcement/refunds/equifax-data-breach-settlement).
2. ENISA. [Stuxnet Analysis](https://www.enisa.europa.eu/news/enisa-news/stuxnet-analysis).
3. US Department of Justice. [Individual Pleads Guilty to Participating in Internet-of-Things Cyberattack in 2016](https://www.justice.gov/usao-nh/pr/individual-pleads-guilty-participating-internet-things-cyberattack-2016).
4. US Department of Energy. [Colonial Pipeline Cyber Incident](https://www.energy.gov/ceser/colonial-pipeline-cyber-incident).
5. CISA and FBI. [CL0P Ransomware Gang Exploits CVE-2023-34362 MOVEit Vulnerability](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/35ecb08).
6. CISA. [Guidance on Remediating Networks Affected by the SolarWinds and Active Directory/M365 Compromise](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/2c60abf).
