# How the run worked: Q67_08_67_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_08_67_048

Page: cote 67, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X02 (none (G05 x1.00)).

## The log

```
2026-12-02 12:47:54 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-02 12:49:48 UTC  CROP  P01 P01_c01.jpg scan_box=94,61,642,154 size=700x119
2026-12-02 12:49:49 UTC  CROP  P02 P02_c01.jpg scan_box=343,171,674,287 size=700x245
2026-12-02 12:49:49 UTC  CROP  P04 P04_c01.jpg scan_box=780,365,1054,457 size=700x235
2026-12-02 12:49:49 UTC  CROP  P05 P05_c01.jpg scan_box=1007,411,1183,490 size=700x314
2026-12-02 12:49:49 UTC  CROP  P05 P05_c02.jpg scan_box=1181,413,1374,513 size=700x363
2026-12-02 12:49:50 UTC  CROP  P06 P06_c01.jpg scan_box=251,454,327,572 size=451x700
2026-12-02 12:49:50 UTC  CROP  P08 P08_c01.jpg scan_box=509,664,779,726 size=700x161
2026-12-02 12:49:50 UTC  CROP  P09 P09_c01.jpg scan_box=780,649,1426,741 size=700x100
2026-12-02 12:49:51 UTC  CROP  P10 P10_c01.jpg scan_box=170,734,703,841 size=700x141
2026-12-02 12:49:51 UTC  CROP  P11 P11_c01.jpg scan_box=382,1023,518,1105 size=700x422
2026-12-02 12:49:51 UTC  CROP  P12 P12_c01.jpg scan_box=697,1214,974,1298 size=700x212
2026-12-02 12:49:51 UTC  CROP  P13 P13_c01.jpg scan_box=180,1278,715,1379 size=700x132
2026-12-02 12:49:52 UTC  CROP  P14 P14_c01.jpg scan_box=565,1529,766,1618 size=700x310 on=G05
2026-12-02 12:49:52 UTC  CROP  P14 P14_c02.jpg scan_box=844,1527,1136,1638 size=700x266 on=G05
2026-12-02 12:49:52 UTC  CROP  P15 P15_c01.jpg scan_box=898,1661,1035,1728 size=700x342
2026-12-02 12:49:52 UTC  CROP  P17 P17_c01.jpg scan_box=1048,1810,1149,1898 size=700x610
2026-12-02 12:49:53 UTC  CROP  P19 P19_c01.jpg scan_box=630,2044,984,2142 size=700x194 on=G06
2026-12-02 12:49:53 UTC  CROP  P19 P19_c02.jpg scan_box=180,2070,613,2130 size=700x97 on=G06
2026-12-02 12:51:53 UTC  READINGS  places=15 letters=29 seen_sha256=d44d1f0349e9344583228f67567473937a1e1e499181d0abc14571769c4a6abe
2026-12-02 12:56:01 UTC  CROP  P19 P19_c03.jpg scan_box=860,2117,1372,2199 size=700x112 on=G06
2026-12-02 13:00:06 UTC  APPLY  places=15 changed=15 page_sha256=d41472dcbcc089805056c49c174d3d9ef9c4112273a2a83a6983a5941b9ec79a answers_sha256=265fd05e3a7407332aeb2b4bd985502391ce7934a257bcf4395be0f964b268da unknown_commands=0
2026-12-02 13:00:07 UTC  DONE  all conditions hold
2026-12-02 13:09:12 UTC  APPLY  places=15 changed=15 page_sha256=33e5933018de42155439aaaa9e9389d633f213bcc6c93f8b5ce56ff2aed14e02 answers_sha256=608770cdb4343aaf15f394ca2dfcea638ef7198d4714e0f2e734ecdcac9a069d unknown_commands=0
2026-12-02 13:09:12 UTC  DONE  all conditions hold
2026-12-02 13:12:05 UTC  DONE  all conditions hold
```
