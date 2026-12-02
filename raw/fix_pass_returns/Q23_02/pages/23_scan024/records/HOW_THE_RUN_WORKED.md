# How the run worked: Q23_02_23_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_02_23_024

Page: cote 23, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:20 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=31
2026-12-02 12:14:47 UTC  CROP  P01 P01_c01.jpg scan_box=305,330,473,456 size=700x525
2026-12-02 12:14:48 UTC  CROP  P01 P01_c02.jpg scan_box=264,147,541,219 size=700x182
2026-12-02 12:14:48 UTC  CROP  P03 P03_c01.jpg scan_box=669,425,769,513 size=700x616
2026-12-02 12:14:48 UTC  CROP  P05 P05_c01.jpg scan_box=1467,539,1650,626 size=700x333
2026-12-02 12:14:48 UTC  CROP  P06 P06_c01.jpg scan_box=98,536,408,900 size=596x700
2026-12-02 12:14:49 UTC  CROP  P07 P07_c01.jpg scan_box=413,645,685,752 size=700x275
2026-12-02 12:14:49 UTC  CROP  P08 P08_c01.jpg scan_box=1055,683,1233,776 size=700x366
2026-12-02 12:14:49 UTC  CROP  P12 P12_c01.jpg scan_box=1245,776,1446,862 size=700x300
2026-12-02 12:14:49 UTC  CROP  P13 P13_c01.jpg scan_box=424,850,595,913 size=700x258
2026-12-02 12:14:49 UTC  CROP  P15 P15_c01.jpg scan_box=994,906,1258,979 size=700x194
2026-12-02 12:14:50 UTC  CROP  P17 P17_c01.jpg scan_box=70,879,268,1223 size=403x700
2026-12-02 12:14:50 UTC  CROP  P22 P22_c01.jpg scan_box=234,1250,347,1342 size=700x570
2026-12-02 12:14:50 UTC  CROP  P24 P24_c01.jpg scan_box=596,1189,1237,1280 size=700x99
2026-12-02 12:14:50 UTC  CROP  P24 P24_c02.jpg scan_box=929,1148,1403,1328 size=700x266
2026-12-02 12:14:50 UTC  CROP  P25 P25_c01.jpg scan_box=367,1336,712,1587 size=700x509
2026-12-02 12:14:51 UTC  CROP  P25 P25_c02.jpg scan_box=165,1479,776,1670 size=700x219
2026-12-02 12:14:51 UTC  CROP  P26 P26_c01.jpg scan_box=1041,1369,1513,1473 size=700x154
2026-12-02 12:14:51 UTC  CROP  P27 P27_c01.jpg scan_box=917,1465,1243,1533 size=700x146
2026-12-02 12:14:51 UTC  CROP  P28 P28_c01.jpg scan_box=948,1537,1207,1632 size=700x257
2026-12-02 12:14:52 UTC  CROP  P29 P29_c01.jpg scan_box=787,1606,908,1682 size=700x440
2026-12-02 12:14:52 UTC  CROP  P31 P31_c01.jpg scan_box=499,1871,629,1933 size=700x334
2026-12-02 12:14:52 UTC  CROP  P31 P31_c02.jpg scan_box=893,1882,1017,1950 size=700x384
2026-12-02 12:14:52 UTC  CROP  P31 P31_c03.jpg scan_box=568,2005,1104,2125 size=700x157
2026-12-02 12:14:52 UTC  CROP  P32 P32_c01.jpg scan_box=672,69,1105,216 size=700x238
2026-12-02 12:15:40 UTC  CROP  P02 P02_c01.jpg scan_box=837,332,928,403 size=700x546
2026-12-02 12:15:41 UTC  CROP  P32 P32_c02.jpg scan_box=1221,100,1322,197 size=700x672
2026-12-02 12:16:49 UTC  READINGS  places=21 letters=40 seen_sha256=5f8a298b9c6f7415a68545c6b254408643f0e5dd6ad445f61bf26bde422035fb
2026-12-02 12:18:55 UTC  CROP  P22 P22_c02.jpg scan_box=601,1196,1192,1275 size=700x94
2026-12-02 12:21:29 UTC  APPLY  places=21 changed=5 page_sha256=7f462b6f8d138338ec6d66b689b71fab223c9a59590435417b609012677765b1 answers_sha256=cccffeb54a9571613b58fe6ab9f63d9334aaa25e0b3790a67cd4e28ef41335a2 unknown_commands=0
2026-12-02 12:21:30 UTC  DONE  all conditions hold
2026-12-02 13:08:48 UTC  DONE  all conditions hold
```
