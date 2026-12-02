# How the run worked: Q116_02_116_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_02_116_008

Page: cote 116, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:25:41 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=11
2026-12-02 19:26:43 UTC  CROP  P02 P02_c01.jpg scan_box=1020,21,1370,184 size=700x326
2026-12-02 19:26:43 UTC  CROP  P03 P03_c01.jpg scan_box=979,218,1119,296 size=700x390
2026-12-02 19:26:43 UTC  CROP  P04 P04_c01.jpg scan_box=322,341,496,427 size=700x346
2026-12-02 19:26:44 UTC  CROP  P06 P06_c01.jpg scan_box=1277,336,1420,411 size=700x367
2026-12-02 19:26:44 UTC  CROP  P08 P08_c01.jpg scan_box=293,669,744,811 size=700x220
2026-12-02 19:26:44 UTC  CROP  P09 P09_c01.jpg scan_box=643,769,773,888 size=700x641
2026-12-02 19:26:45 UTC  CROP  P10 P10_c01.jpg scan_box=287,1014,398,1091 size=700x486
2026-12-02 19:26:45 UTC  CROP  P11 P11_c01.jpg scan_box=423,1118,817,1230 size=700x199
2026-12-02 19:26:45 UTC  CROP  P11 P11_c02.jpg scan_box=903,1092,1204,1203 size=700x258
2026-12-02 19:27:58 UTC  CROP  P11 P11_c03.jpg scan_box=501,1142,577,1206 size=700x589
2026-12-02 19:29:03 UTC  READINGS  places=8 letters=15 seen_sha256=2f48bb77eca887d6e27b31a62e35c595a7a49334013835964b7aab8b74e43e17
2026-12-02 19:32:41 UTC  APPLY  places=8 changed=1 page_sha256=f9a0f4cf27a6ccf73df1a899af091f9b14042f6cfae4d8064648aa34af3a62f6 answers_sha256=740f6e30810f577c5954158a016e8b87610b6d361d080c33cd6f0036bd40f4fc unknown_commands=0
2026-12-02 19:32:41 UTC  DONE  all conditions hold
2026-12-02 19:43:30 UTC  APPLY  places=8 changed=1 page_sha256=f9a0f4cf27a6ccf73df1a899af091f9b14042f6cfae4d8064648aa34af3a62f6 answers_sha256=630774705f538414b1362a7ecbe400fdb5f824beea4bff5594397c07a3c9b994 unknown_commands=0
2026-12-02 19:43:30 UTC  DONE  all conditions hold
2026-12-02 19:44:04 UTC  DONE  all conditions hold
```
