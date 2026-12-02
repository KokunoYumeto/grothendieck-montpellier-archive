# How the run worked: Q80_12_80_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_12_80_073

Page: cote 80, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:15:11 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-02 13:16:51 UTC  CROP  P02 P02_c01.jpg scan_box=339,24,538,92 size=700x239
2026-12-02 13:16:52 UTC  CROP  P04 P04_c01.jpg scan_box=1505,104,1660,160 size=700x253
2026-12-02 13:16:52 UTC  CROP  P06 P06_c01.jpg scan_box=323,135,561,213 size=700x229 on=G01
2026-12-02 13:16:52 UTC  CROP  P06 P06_c02.jpg scan_box=846,256,1158,366 size=700x247
2026-12-02 13:16:52 UTC  CROP  P06 P06_c03.jpg scan_box=441,339,720,439 size=700x251
2026-12-02 13:16:52 UTC  CROP  P07 P07_c01.jpg scan_box=124,438,353,545 size=700x327
2026-12-02 13:16:52 UTC  CROP  P08 P08_c01.jpg scan_box=1460,460,1660,534 size=700x259
2026-12-02 13:16:53 UTC  CROP  P08 P08_c02.jpg scan_box=1121,585,1458,684 size=700x206
2026-12-02 13:16:53 UTC  CROP  P08 P08_c03.jpg scan_box=466,639,999,735 size=700x126
2026-12-02 13:16:53 UTC  CROP  P08 P08_c04.jpg scan_box=736,697,1113,779 size=700x152
2026-12-02 13:16:53 UTC  CROP  P09 P09_c01.jpg scan_box=128,911,345,1012 size=700x326
2026-12-02 13:16:53 UTC  CROP  P10 P10_c01.jpg scan_box=895,884,995,950 size=700x462
2026-12-02 13:16:53 UTC  CROP  P11 P11_c01.jpg scan_box=47,1096,354,1186 size=700x205
2026-12-02 13:19:08 UTC  READINGS  places=11 letters=21 seen_sha256=e47b5065bb360fde06be1cdc5c42f5d2b919b21b2e839d4d2dd0846502448178
2026-12-02 13:27:40 UTC  APPLY  places=11 changed=5 page_sha256=831fc3ef6e5c642b0dfcbf74aff8fff1c1bc98febbd4d09f4a49192fd41054ef answers_sha256=c3cba75e99e843c77835807179b78fc94c89de953601b9f5bc36a18ab221bcc3 unknown_commands=1
2026-12-02 13:27:40 UTC  DONE  all conditions hold
2026-12-02 13:29:29 UTC  DONE  all conditions hold
```
