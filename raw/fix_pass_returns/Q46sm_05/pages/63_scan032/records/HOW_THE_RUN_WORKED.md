# How the run worked: Q46sm_05_63_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46sm_05_63_032

Page: cote 63, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:21:38 UTC  PLACES  places=1 pictures=5 his=0 placed_by_map=23
2026-12-02 16:22:32 UTC  CROP  P25 P25_c01.jpg scan_box=1203,1253,1678,1476 size=700x329
2026-12-02 16:22:32 UTC  CROP  X01 X01_c01.jpg scan_box=999,306,1534,371 size=700x85 on=G01
2026-12-02 16:22:32 UTC  CROP  P24 P24_c01.jpg scan_box=1547,982,1685,1093 size=700x563
2026-12-02 16:23:31 UTC  READINGS  places=1 letters=1 seen_sha256=5250e18b88be4e86523e3a61b430d6e6f95cb489ef9494614fd75cc4d9b0d5e2
2026-12-02 16:26:25 UTC  APPLY  places=1 changed=0 page_sha256=376d1abc4ce97b9674a6a6e0bfee0a722a68bf6fdefeaac7379bf4e3c860e51b answers_sha256=82973ad65618d42bb167a57f5b78da6027ba5ebdf1091ef0564802b3d2e5237c unknown_commands=0
2026-12-02 16:26:25 UTC  DONE  all conditions hold
2026-12-02 16:28:00 UTC  DONE  all conditions hold
```
