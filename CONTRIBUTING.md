# Contributing reports and small improvements

Start with the [CPU-only walkthrough](docs/try-it.md). Useful reports include a failed check, an unclear handoff, a recovery limitation, or a concrete application of the architecture.

Search [existing issues](https://github.com/ninja0427/Episodic-Agent-Architecture/issues) before reporting. Include the commit, environment, exact commands, expected result, actual result, and whether you used the deterministic fixture or a real AI worker. Preserve incomplete and failed attempts; explain retries and changes of conditions.

Disclose whether you are an independent user, a project author, or testing at someone's request. Keep those categories separate in the [community evidence register](research/community-evidence.md). A self-test, bot check, star, or download is not independent adoption. Reports do not need to endorse the project.

Do not upload credentials, private conversations, personal paths, customer data, or material you cannot redistribute. Minimal public examples and redacted excerpts are preferable to raw logs. No private identity or contact information is required. Ask for explicit permission before quoting a report as a testimonial.

For a fix, link the report, keep the change focused, and check both changed and relevant existing behavior. Preserve the original report and record corrections separately. A proposed fix, a merged fix, and an improvement confirmed by the reporter are distinct outcomes.

Keep the original scope: fresh CLI processes do not require model reloads; an outer runner may loop; a completed synthetic fixture does not demonstrate better AI quality or lower cost. Follow the [evaluation protocol](research/evaluation-protocol.md) for comparative claims and retain negative outcomes.

Maintainers update `PUBLICATION-MANIFEST.json` after reviewing changed files and run `python tools/verify_manifest.py`. The manifest checks file identity, not the truth of a claim.
