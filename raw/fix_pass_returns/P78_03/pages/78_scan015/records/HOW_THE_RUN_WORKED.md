# How the run worked: P78_03_78_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_03_78_015

Page: cote 78, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:13 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=20
2026-12-02 08:03:22 UTC  CROP  P01 P01_c01.jpg scan_box=287,282,546,382 size=700x270
2026-12-02 08:03:22 UTC  CROP  P02 P02_c01.jpg scan_box=274,399,411,564 size=581x700
2026-12-02 08:03:22 UTC  CROP  P03 P03_c01.jpg scan_box=426,466,684,541 size=700x203
2026-12-02 08:03:23 UTC  CROP  P04 P04_c01.jpg scan_box=544,710,1327,803 size=700x83
2026-12-02 08:03:23 UTC  CROP  P04 P04_c02.jpg scan_box=287,803,812,879 size=700x101
2026-12-02 08:03:23 UTC  CROP  P05 P05_c01.jpg scan_box=404,826,823,937 size=700x185
2026-12-02 08:03:23 UTC  CROP  P07 P07_c01.jpg scan_box=287,1064,623,1153 size=700x185
2026-12-02 08:03:23 UTC  CROP  P08 P08_c01.jpg scan_box=769,1046,1090,1151 size=700x229
2026-12-02 08:03:23 UTC  CROP  P09 P09_c01.jpg scan_box=1149,1040,1366,1134 size=700x303
2026-12-02 08:03:23 UTC  CROP  P10 P10_c01.jpg scan_box=1353,990,1535,1109 size=700x458
2026-12-02 08:03:24 UTC  CROP  P11 P11_c01.jpg scan_box=631,1190,864,1283 size=700x279
2026-12-02 08:03:24 UTC  CROP  P13 P13_c01.jpg scan_box=508,1232,1123,1306 size=700x84
2026-12-02 08:03:24 UTC  CROP  P13 P13_c02.jpg scan_box=1120,1197,1664,1305 size=700x139
2026-12-02 08:03:24 UTC  CROP  P14 P14_c01.jpg scan_box=1353,1473,1620,1567 size=700x246
2026-12-02 08:03:24 UTC  CROP  P16 P16_c01.jpg scan_box=514,1721,800,1786 size=700x159
2026-12-02 08:03:24 UTC  CROP  P17 P17_c01.jpg scan_box=335,1812,620,1958 size=700x359
2026-12-02 08:03:24 UTC  CROP  P18 P18_c01.jpg scan_box=1230,1783,1502,1879 size=700x247
2026-12-02 08:03:24 UTC  CROP  P19 P19_c01.jpg scan_box=612,1985,875,2096 size=700x295
2026-12-02 08:03:25 UTC  CROP  P20 P20_c01.jpg scan_box=685,2108,1196,2199 size=700x125
2026-12-02 08:03:25 UTC  CROP  P20 P20_c02.jpg scan_box=306,2116,427,2201 size=700x492
2026-12-02 08:04:59 UTC  READINGS  places=17 letters=34 seen_sha256=64312e4e1142ac613be1fbb0cef9fcb458e2e63856f0a9c618dd990d61b06452
2026-12-02 08:06:37 UTC  CROP  P11 P11_c02.jpg scan_box=849,1185,1040,1271 size=700x315
2026-12-02 08:08:15 UTC  APPLY  places=17 changed=9 page_sha256=a898adc8986f70e9cfece29ace7a9bcd1b1fc860de7c76f23dbd868fbccda472 answers_sha256=57204c8ca7a8464ba39b2cc7d7519af796c596db8eefc61fea64c8ec7335556f unknown_commands=0
2026-12-02 08:08:15 UTC  DONE  all conditions hold
2026-12-02 08:19:52 UTC  APPLY  places=17 changed=9 page_sha256=a898adc8986f70e9cfece29ace7a9bcd1b1fc860de7c76f23dbd868fbccda472 answers_sha256=57204c8ca7a8464ba39b2cc7d7519af796c596db8eefc61fea64c8ec7335556f unknown_commands=0
2026-12-02 08:19:52 UTC  DONE  all conditions hold
2026-12-02 08:30:13 UTC  DONE  all conditions hold
```
