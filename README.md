# Networks and Systems Security Lab Portfolio

All of my practical exercises and reflections for Networks and Systems Security.

This portfolio is organised by teaching week. Each completed entry includes the aim of the exercise, the method and relevant code, evidence of the results, and a reflection on the security principles and limitations explored.

## Weekly work

| Week | Topic |
| --- | --- |
| 1 | Foundations of computer security and career readiness |
| 2 | RSA and AES encryption over Python sockets |
| 3 | Authentication and access control |
| 4 | Malware detection and defensive simulations |
| 5 | Web application security scanning with Wapiti |
| 6 | Static analysis of a benign Windows executable |
| 7 | Reconnaissance, port scanning and service detection |
| 8 | Assessment feedback and portfolio review - no separate coding exercise |
| 9 | Generative AI security: local models, security experiments and defences |

## Overall reflection

These labs helped me connect security concepts with practical results. Encryption, password hashing, file checking, web scanning and local AI testing covered different topics, but a repeated lesson was that getting a script to run is only the starting point. I also needed to understand what the output showed and what it could not prove.

The encryption exercise made the difference between confidentiality and integrity clearer: recovering the original message did not mean that the design protected against tampering. The file-checking and scanning exercises showed a similar need for context. A changed hash can reveal a modification without explaining whether it was malicious, while a scan with no open ports only describes the ports and address tested at that time. The AI exercises reinforced this lesson because confident, detailed responses were not automatically accurate or evidence that an attack had succeeded.

Troubleshooting was another important part of the work. I encountered missing files, Python environment issues and an API request that did not return the expected information. Working through these problems showed me why clear folder structures, compatible software versions and saved evidence matter. It was also important to record unsuccessful results honestly instead of making the write-up look more complete than the evidence supported.

I am more familiar with the tools now, but I still need practice explaining the code in my own words and using the techniques independently. My next step is to revisit the scripts, explain the purpose of each main section and connect the results to the security principle being tested. I would also benefit from genuine peer feedback, since my individual career reflection did not replace the discussion requested in Week 2.
