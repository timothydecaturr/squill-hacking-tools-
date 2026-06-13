Squillive Vetting Checklist

Before publishing any packaged archives or distributing third‑party binaries, follow this checklist:

1. Authorization
   - Confirm you have legal authorization to redistribute each tool.
   - Obtain explicit written permission when required by the upstream license.

2. License scanning
   - Run scancode-toolkit or similar to extract license metadata for each package.
   - Flag packages with restrictive licenses (e.g., non-redistributable, commercial-only).

3. Malware scanning
   - Upload produced archives or binaries to VirusTotal (API) for a multi‑engine scan.
   - Investigate any engines that flag a tool; get consensus and human review before publishing.

4. Checksums & signatures
   - Prefer upstream signed releases; verify signatures against upstream keys.
   - If only checksums are provided, validate SHA256 checksums.

5. Attribution
   - Include license text and copyright notices for redistributable tools.

6. Release process
   - Use GitHub Releases with signed artifacts and checksums.
   - Gated publication: manual approval required for any heavy artifact release.

7. Documentation
   - Add per-tool pages with license, official URL, and recommended usage (legal/defensive only).

8. Incident response
   - Maintain a disclosure contact and process for takedown if an upstream author objects.
