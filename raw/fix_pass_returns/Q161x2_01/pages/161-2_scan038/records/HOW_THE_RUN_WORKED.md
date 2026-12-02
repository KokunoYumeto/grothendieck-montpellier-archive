# How the run worked: Q161x2_01_161-2_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_01_161-2_038

Page: cote 161-2, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:14 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=11
2026-12-02 08:55:33 UTC  CROP  P01 P01_c01.jpg scan_box=66,27,369,108 size=700x187
2026-12-02 08:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=472,243,960,358 size=700x165
2026-12-02 08:55:33 UTC  CROP  P02 P02_c02.jpg scan_box=483,125,968,233 size=700x156
2026-12-02 08:55:33 UTC  CROP  P03 P03_c01.jpg scan_box=14,353,272,688 size=539x700 on=G02
2026-12-02 08:55:33 UTC  CROP  P04 P04_c01.jpg scan_box=311,351,904,581 size=700x272
2026-12-02 08:55:33 UTC  CROP  P04 P04_c02.jpg scan_box=355,572,1002,765 size=700x209
2026-12-02 08:55:33 UTC  CROP  P05 P05_c01.jpg scan_box=990,350,1166,428 size=700x310
2026-12-02 08:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=173,832,565,987 size=700x277
2026-12-02 08:55:50 UTC  CROP  P07 P07_c01.jpg scan_box=847,1041,1242,1142 size=700x179
2026-12-02 08:55:50 UTC  CROP  P07 P07_c02.jpg scan_box=92,1146,662,1266 size=700x147
2026-12-02 08:55:50 UTC  CROP  P08 P08_c01.jpg scan_box=883,1572,1278,1700 size=700x227
2026-12-02 08:55:51 UTC  CROP  P08 P08_c02.jpg scan_box=118,1454,782,1560 size=700x112
2026-12-02 08:55:51 UTC  CROP  P09 P09_c01.jpg scan_box=810,1461,1197,1590 size=700x233
2026-12-02 08:55:51 UTC  CROP  P10 P10_c01.jpg scan_box=714,967,1124,1069 size=700x174 on=G03
2026-12-02 08:55:51 UTC  CROP  P11 P11_c01.jpg scan_box=687,935,1181,1023 size=700x125 on=G03
2026-12-02 08:55:51 UTC  CROP  P12 P12_c01.jpg scan_box=973,162,1368,793 size=438x700
2026-12-02 08:55:51 UTC  CROP  P13 P13_c01.jpg scan_box=954,1096,1374,1724 size=468x700
2026-12-02 08:56:37 UTC  CROP  P10 P10_c02.jpg scan_box=152,1326,675,1506 size=700x241 on=G05
2026-12-02 08:58:02 UTC  READINGS  places=13 letters=25 seen_sha256=feabe5a11f860cecefa086c1ed1500b01db2ba3c7a6be7441824ffa13ffb20b0
2026-12-02 08:58:59 UTC  CROP  P13 P13_c02.jpg scan_box=1136,546,1374,1199 size=255x700
2026-12-02 09:09:45 UTC  APPLY  places=13 changed=11 page_sha256=2b4e30e8f9e7ffb224e4f689b24cd35fce677eef031d6145b2936e67fed697bb answers_sha256=80bddc1bc7ed6d7006387661c9b462fc3caa95ffc92f5d74648ecb3337dbdd2d unknown_commands=1
2026-12-02 09:09:45 UTC  DONE  all conditions hold
2026-12-02 09:11:34 UTC  APPLY  places=13 changed=11 page_sha256=2ec03e3e394c6f370e3d8990b826cc474324245c2a0ee39ac812ddbf29cfd4e4 answers_sha256=c42778384fdf33e3699df858a2f7456757d55a0c69f9a47f59041d2056f07deb unknown_commands=0
2026-12-02 09:11:34 UTC  DONE  all conditions hold
2026-12-02 09:14:08 UTC  DONE  all conditions hold
```
