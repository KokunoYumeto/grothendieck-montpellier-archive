# How the run worked: Q18_08_18_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_08_18_062

Page: cote 18, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 19:26:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:05:20 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-02 19:07:43 UTC  CROP  P01 P01_c01.jpg scan_box=408,87,653,167 size=700x229
2026-12-02 19:07:43 UTC  CROP  P04 P04_c01.jpg scan_box=1515,241,1673,370 size=700x572
2026-12-02 19:07:43 UTC  CROP  P04 P04_c02.jpg scan_box=688,401,1011,522 size=700x262
2026-12-02 19:07:43 UTC  CROP  P05 P05_c01.jpg scan_box=526,682,1078,797 size=700x146
2026-12-02 19:07:43 UTC  CROP  P05 P05_c02.jpg scan_box=723,560,948,671 size=700x345
2026-12-02 19:07:44 UTC  CROP  P06 P06_c01.jpg scan_box=607,847,857,958 size=700x311
2026-12-02 19:07:44 UTC  CROP  P08 P08_c01.jpg scan_box=504,1028,771,1103 size=700x197
2026-12-02 19:07:44 UTC  CROP  P09 P09_c01.jpg scan_box=791,1197,898,1298 size=700x661
2026-12-02 19:07:44 UTC  CROP  P11 P11_c01.jpg scan_box=1325,1646,1664,1744 size=700x202
2026-12-02 19:07:44 UTC  CROP  P11 P11_c02.jpg scan_box=1379,1748,1671,1846 size=700x235
2026-12-02 19:07:45 UTC  CROP  P12 P12_c01.jpg scan_box=21,220,285,384 size=700x435
2026-12-02 19:11:48 UTC  READINGS  places=8 letters=16 seen_sha256=bc6aea56e83cde3ef6918c4cc69e95cf72397c75b8794812fa8de29edbfef0ae
2026-12-02 19:17:15 UTC  CROP  X01 X01_c01.jpg scan_box=640,916,728,984 size=700x541 on=G02
2026-12-02 19:21:44 UTC  CROP  P10 P10_c01.jpg scan_box=999,1369,1107,1457 size=700x570
2026-12-02 19:25:20 UTC  APPLY  places=8 changed=7 page_sha256=ed3ac4b752f06cac51b8bf96f1aee3ee7bba4623fe4ccd5081267014affd627b answers_sha256=d72c5bd3633cd08befe15ac6b300f19a0fa774affbdd0a139afc1c23b5f05b43 unknown_commands=0
2026-12-02 19:25:20 UTC  DONE  all conditions hold
2026-12-02 19:26:10 UTC  DONE  all conditions hold
```
