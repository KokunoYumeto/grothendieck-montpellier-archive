# How the run worked: Q93_19_93_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_19_93_021

Page: cote 93, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:26:37 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-03 08:27:16 UTC  CROP  P01 P01_c01.jpg scan_box=247,1184,293,1242 size=555x700
2026-12-03 08:27:17 UTC  CROP  P03 P03_c01.jpg scan_box=167,1234,457,1310 size=700x183 on=G01
2026-12-03 08:27:17 UTC  CROP  P03 P03_c02.jpg scan_box=242,1236,314,1280 size=700x428 on=G01
2026-12-03 08:28:23 UTC  READINGS  places=2 letters=2 seen_sha256=a6875a5ce9a931ce6d75c04ec6fa1aa93405ad566e00d81654e6ea3906242786
2026-12-03 08:29:19 UTC  APPLY  places=2 changed=2 page_sha256=cdb04144cb22e3767352bba39fcc32cdbeae1d455c28a50dbd6a5e149aa9863c answers_sha256=c3e2307b2b8f612d28b3bb2edfffb7daaa95188728de5890a4cca2b2f5556357 unknown_commands=0
2026-12-03 08:29:19 UTC  DONE  all conditions hold
2026-12-03 08:36:11 UTC  DONE  all conditions hold
```
