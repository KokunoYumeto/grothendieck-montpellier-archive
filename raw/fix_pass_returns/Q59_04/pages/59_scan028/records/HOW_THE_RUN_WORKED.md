# How the run worked: Q59_04_59_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_04_59_028

Page: cote 59, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:43:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:36 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=23
2026-12-02 12:27:06 UTC  CROP  P02 P02_c01.jpg scan_box=246,181,871,377 size=700x220
2026-12-02 12:27:06 UTC  CROP  P03 P03_c01.jpg scan_box=1088,303,1311,392 size=700x279
2026-12-02 12:27:07 UTC  CROP  P03 P03_c02.jpg scan_box=937,339,1085,415 size=700x359
2026-12-02 12:27:07 UTC  CROP  P04 P04_c01.jpg scan_box=269,715,389,771 size=700x327
2026-12-02 12:27:07 UTC  CROP  P05 P05_c01.jpg scan_box=294,774,464,835 size=700x251
2026-12-02 12:27:07 UTC  CROP  P06 P06_c01.jpg scan_box=1131,736,1220,816 size=700x629
2026-12-02 12:27:07 UTC  CROP  P10 P10_c01.jpg scan_box=1015,906,1115,978 size=700x504
2026-12-02 12:27:08 UTC  CROP  P11 P11_c01.jpg scan_box=888,985,986,1042 size=700x407
2026-12-02 12:27:08 UTC  CROP  P13 P13_c01.jpg scan_box=822,1301,923,1383 size=700x568
2026-12-02 12:27:08 UTC  CROP  P14 P14_c01.jpg scan_box=532,1415,620,1479 size=700x509
2026-12-02 12:27:08 UTC  CROP  P19 P19_c01.jpg scan_box=1047,1577,1276,1723 size=700x446
2026-12-02 12:27:08 UTC  CROP  P20 P20_c01.jpg scan_box=1268,1614,1434,1709 size=700x401
2026-12-02 12:27:09 UTC  CROP  P22 P22_c01.jpg scan_box=379,1869,454,1934 size=700x607
2026-12-02 12:27:09 UTC  CROP  P24 P24_c01.jpg scan_box=7,1442,335,1796 size=649x700 on=page.jpg
2026-12-02 12:30:45 UTC  CROP  P24 P24_c02.jpg scan_box=205,1488,327,1614 size=678x700 on=page.jpg
2026-12-02 12:31:49 UTC  READINGS  places=13 letters=25 seen_sha256=c6134e30d86acaec65e2853fee770f5c3ff66857690e02e7452f84f43d7d4cf6
2026-12-02 12:42:06 UTC  APPLY  places=13 changed=9 page_sha256=771e94965aa996498da768a7b2eb3f01eb3bcb7fd84dcd7f016f694cdd078e25 answers_sha256=ab544fda5f0b2f34979b2454ca64e2f5b30f2b3568118faff2529d9949f2adf3 unknown_commands=0
2026-12-02 12:42:06 UTC  DONE  all conditions hold
2026-12-02 12:43:35 UTC  DONE  all conditions hold
```
