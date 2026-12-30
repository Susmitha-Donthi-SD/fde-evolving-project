# Synthetic data

Everything here is **invented**. No real client or counterparty data, ever.

This folder holds a tiny starter sample so the skeleton runs. Replace or extend it with
the Hatchtra synthetic data pack (Appendix B): 40 SOPs, 300 historical tickets,
120 counterparty emails, 5,000 trades, 150 SSI records, policy extracts.

| File | Used by |
|------|---------|
| `sample_breaks.json` | API store (ops console list) |
| `sample_trades.json` | trade lookup tool / MCP server |
| `sample_ssi.json` | SSI lookup tool / MCP server (confidential) |
| `sops/*.md` | local RAG baseline (`sdc.rag`) |
