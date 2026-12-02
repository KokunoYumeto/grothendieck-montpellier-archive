# How the run worked: Q23_13_23_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_13_23_097

Page: cote 23, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:07 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-02 09:31:06 UTC  CROP  P05 P05_c01.jpg scan_box=1443,429,1613,511 size=700x338
2026-12-02 09:31:06 UTC  CROP  P06 P06_c01.jpg scan_box=1066,548,1187,632 size=700x486
2026-12-02 09:31:06 UTC  CROP  P08 P08_c01.jpg scan_box=334,821,924,956 size=700x160
2026-12-02 09:31:06 UTC  CROP  P09 P09_c01.jpg scan_box=587,1173,768,1293 size=700x464
2026-12-02 09:31:06 UTC  CROP  P09 P09_c02.jpg scan_box=948,1166,1250,1291 size=700x290
2026-12-02 09:31:06 UTC  CROP  P10 P10_c01.jpg scan_box=883,1310,1117,1381 size=700x212
2026-12-02 09:31:06 UTC  CROP  P13 P13_c01.jpg scan_box=651,1388,783,1463 size=700x398
2026-12-02 09:31:07 UTC  CROP  P14 P14_c01.jpg scan_box=747,1491,1225,1612 size=700x177
2026-12-02 09:31:07 UTC  CROP  P17 P17_c01.jpg scan_box=1133,1855,1506,2019 size=700x308 on=page.jpg
2026-12-02 09:31:07 UTC  CROP  P18 P18_c01.jpg scan_box=11,277,342,624 size=668x700 on=page.jpg
2026-12-02 09:31:07 UTC  CROP  P18 P18_c02.jpg scan_box=7,597,354,981 size=633x700 on=page.jpg
2026-12-02 09:31:07 UTC  CROP  P18 P18_c03.jpg scan_box=3,943,399,1430 size=569x700 on=page.jpg
2026-12-02 09:31:07 UTC  CROP  X01 X01_c01.jpg scan_box=909,129,1122,213 size=700x276 on=page.jpg
2026-12-02 09:32:55 UTC  READINGS  places=10 letters=20 seen_sha256=c236c00b5f9c6c65f7750d63f52760499d76f923037401599ae8b33579e82ea1
2026-12-02 09:35:31 UTC  CROP  X02 X02_c01.jpg scan_box=1242,1691,1381,1766 size=700x378 on=G04
2026-12-02 09:38:27 UTC  APPLY  places=10 changed=6 page_sha256=407cddcfae004e3e1a157900a1d4aaebbed11c89a2c09cf644562a0462176ff7 answers_sha256=c0bd7738efe58a30352b915902569319766d9f24083e697671342fc0f8e68a02 unknown_commands=0
2026-12-02 09:38:27 UTC  DONE  all conditions hold
2026-12-02 09:40:12 UTC  DONE  all conditions hold
```
