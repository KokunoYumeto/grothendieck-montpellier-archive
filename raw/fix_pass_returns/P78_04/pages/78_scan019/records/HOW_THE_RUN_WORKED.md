# How the run worked: P78_04_78_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_04_78_019

Page: cote 78, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:09 UTC.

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
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:56 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=19
2026-12-02 08:03:41 UTC  CROP  P02 P02_c01.jpg scan_box=1415,167,1599,250 size=700x316
2026-12-02 08:03:41 UTC  CROP  P03 P03_c01.jpg scan_box=578,269,955,337 size=700x126
2026-12-02 08:03:41 UTC  CROP  P04 P04_c01.jpg scan_box=327,388,403,458 size=700x645
2026-12-02 08:03:41 UTC  CROP  P07 P07_c01.jpg scan_box=1241,464,1549,605 size=700x320
2026-12-02 08:03:41 UTC  CROP  P08 P08_c01.jpg scan_box=1248,894,1308,992 size=429x700
2026-12-02 08:03:41 UTC  CROP  P09 P09_c01.jpg scan_box=862,1317,1070,1396 size=700x266
2026-12-02 08:03:41 UTC  CROP  P11 P11_c01.jpg scan_box=617,1603,982,1728 size=700x240
2026-12-02 08:03:41 UTC  CROP  P11 P11_c02.jpg scan_box=1073,1597,1496,1711 size=700x189
2026-12-02 08:03:42 UTC  CROP  P12 P12_c01.jpg scan_box=335,1742,540,1868 size=700x430
2026-12-02 08:03:42 UTC  CROP  P13 P13_c01.jpg scan_box=568,1780,820,1881 size=700x281
2026-12-02 08:03:42 UTC  CROP  P15 P15_c01.jpg scan_box=1193,1871,1549,1967 size=700x189
2026-12-02 08:03:42 UTC  CROP  P18 P18_c01.jpg scan_box=906,2022,1156,2144 size=700x342
2026-12-02 08:03:42 UTC  CROP  P19 P19_c01.jpg scan_box=1384,2175,1612,2278 size=700x316
2026-12-02 08:03:42 UTC  CROP  P21 P21_c01.jpg scan_box=71,1143,151,1251 size=519x700
2026-12-02 08:03:42 UTC  CROP  P21 P21_c02.jpg scan_box=19,15,267,191 size=700x497
2026-12-02 08:04:32 UTC  READINGS  places=13 letters=26 seen_sha256=4f453e8fbec18904a200de2e080e43d5d7a419c6cd8e01b7d20b66709e33e9d3
2026-12-02 08:06:37 UTC  APPLY  places=13 changed=6 page_sha256=27d09088841af67a68c516553239375747938e1212e691ed47dc9078be4e8fa1 answers_sha256=ca460b64194564314f048ebbb3f5dc06c6ec727eee8d62aacbc2e07cef324d77 unknown_commands=0
2026-12-02 08:06:37 UTC  DONE  all conditions hold
2026-12-02 08:30:09 UTC  DONE  all conditions hold
```
