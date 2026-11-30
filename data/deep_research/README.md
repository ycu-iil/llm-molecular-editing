# Editing idea library construction records

This directory contains the retained construction inputs and outputs for the five editing idea libraries in [`../strategy_libraries`](../strategy_libraries/).

Each of `General/`, `EGFR/`, `TK/`, `STAB/`, and `PERM/` contains `prompt.md` and three saved research outputs, `runs/run_00.md` through `run_02.md`.

Two merge prompts were used:

- `General/merge_prompt.md` for the General library.
- `shared/merge_prompt.md` for the four property-focused libraries.

Each library directory contains a `merge_response.md` with the model's merge audit, evidence table, and final strategy JSON.
The General response was transcribed from a saved conversation PDF and retains print line breaks in some table cells.
The EGFR and PERM responses were converted to Markdown from the saved shared-page text and code blocks.
The TK and STAB responses are retained Markdown copies.
The General final source assignments were checked against the supplied merge output and are listed in the [editing idea library README](../strategy_libraries/README.md).
Rerunning a research prompt can produce different search results and library contents.

## Source conversations

| Property | Run 00 | Run 01 | Run 02 | Merge response |
| --- | --- | --- | --- | --- |
| `EGFR` | [ChatGPT conversation](https://chatgpt.com/share/6a7d81a5-e638-83ea-ad0c-a21e05298524) | [ChatGPT conversation](https://chatgpt.com/share/6a7e6f56-e630-83e9-aa70-6722822cc66a) | [ChatGPT conversation](https://chatgpt.com/share/6a7e9c8b-1f58-83e9-8036-5c4281f23fdb) | [Merge response](EGFR/merge_response.md) |
| `TK` | [ChatGPT conversation](https://chatgpt.com/share/6a7d815d-1bec-83e8-8819-596969b4cddd) | [ChatGPT conversation](https://chatgpt.com/share/6a7e6f43-bac8-83ee-a405-8043fbd54225) | [ChatGPT conversation](https://chatgpt.com/share/6a7e9e18-00ac-83e8-b70e-bc0636df4515) | [Merge response](TK/merge_response.md) |
| `STAB` | [ChatGPT conversation](https://chatgpt.com/share/6a7d80db-aec8-83ea-adb1-116f2b3d75c5) | [ChatGPT conversation](https://chatgpt.com/share/6a7e6f2e-e2d0-83e9-b269-3feb0adce1a7) | [ChatGPT conversation](https://chatgpt.com/share/6a7e9e68-9a74-83e9-8a70-87e3b8a4e5ea) | [Merge response](STAB/merge_response.md) |
| `PERM` | [ChatGPT conversation](https://chatgpt.com/share/6a7d812c-6c68-83ea-86b0-9d6c302a204e) | [ChatGPT conversation](https://chatgpt.com/share/6a7e6f14-7774-83ee-b183-c48117f454e0) | [ChatGPT conversation](https://chatgpt.com/share/6a7e9c22-44b4-83e8-b1a9-87d77dfc9b1e) | [Merge response](PERM/merge_response.md) |
| `General` | [ChatGPT conversation](https://chatgpt.com/share/6ae2cdb7-d760-83ee-af51-9bfb45e16ed3) | [ChatGPT conversation](https://chatgpt.com/share/6ae2cdcb-0de8-83ee-ae36-32b01a91ba5c) | [ChatGPT conversation](https://chatgpt.com/share/6ae2cdd1-558c-83ee-83c1-a44eef407130) | [Merge response](General/merge_response.md) |
