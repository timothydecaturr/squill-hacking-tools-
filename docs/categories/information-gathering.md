# Information Gathering

Short purpose: Tools to discover assets, map networks, and collect OSINT.

Representative tools (index entries below are short; each tool should have its own page in docs/categories/):

- Nmap — network scanner and host discovery. (Website: https://nmap.org/)
- Amass — subdomain enumeration and asset discovery. (GitHub: https://github.com/OWASP/Amass)
- theHarvester — email and subdomain harvesting. (GitHub: https://github.com/laramies/theHarvester)
- Shodan — Internet‑connected device search engine. (Website: https://www.shodan.io/)

What to include per tool (metadata template)
- name
- category
- short_description
- official_url
- supported_os
- primary_license
- upstream_release_url (optional)
- checksum (optional)
- notes (e.g., recommended learning resources, legal caveats)

Example metadata JSON (docs/_metadata.json) is used by scripts to drive packaging and site generation.

Note: This page is a sample. Populate the other categories in docs/categories/ similarly. Do not include exploit steps here; link to legal labs for safe practice.