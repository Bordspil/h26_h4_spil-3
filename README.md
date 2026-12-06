# Hestakeppni (h26_h4_spil-3)

## Inngangur
**Höfundar:** Egill Orri Ström Ólafsson og Ernir Þór Stefánsson

**Lýsing á verkefni:** 
Hestakeppni er hraðskreiður og spennandi tveggja manna kapphlaupsleikur (1v1) sem knúinn er af ESP32 örtölvu. Markmið spilsins er að koma sínum hesti fyrstum í mark með því að ýta á vinstri og hægri takkann til skiptis í réttum takti. Á sama tíma þurfa leikmenn að halda einbeitingunni, því ef ýtt er tvisvar á sama takkann hrasar hesturinn og hægir á sér. Einnig getur miðjutakki farið að blikka á miðri leið og þá þarf að bregðast hratt við og ýta á hann til að tefjast ekki. Staða keppenda er sýnd í rauntíma með 12 LED perum og sá sem kveikir fyrstur á allri ljósaröðinni stendur uppi sem sigurvegari.

---

## Spilareglur

### Markmið
Vertu fyrstur að kveikja á öllum 12 perunum og komdu hestinum þínum fyrstum í mark.

### Svona virkar leikurinn
Þessi leikur er einn á móti einum (1v1).

* **Hlaupið:** Ýttu á vinstri og hægri takkann til skiptis eins hratt og þú getur til að láta hestinn hlaupa.
* **Passaðu taktinn:** Ef þú ýtir á sama takkann tvisvar í röð hrasar hesturinn og hægir á sér.
* **Miðjutakkinn:** Þegar takkinn í miðjunni fer að blikka þarftu að vera snöggur að ýta á hann, annars tefst hesturinn.
* **Staðan:** Ljósin 12 í miðjunni sýna hversu langt þú ert kominn. Þegar 12. peran kviknar ertu kominn í mark og hefur unnið!

---

## Kóði
Kóðinn sem keyrir á ESP32 örtölvunni er vel útskýrður með athugasemdum (comments) og má finna hér:
* [Skoða main.py kóðaskrá](main.py) *vantar*

### QR-kóði fyrir síðunna í síma
Skannaðu QR-kóðann til að opna reglurnar í síma:

![QR-kóði fyrir síðunna í síma](QR_Code_1795793995.png)

---

## Myndefni

### Pappírsfrumgerð
![Pappírsfrumgerð af spilinu](myndir/pappirsfrumgerd.jpg) *vantar*

### Borðspilið
![Fullklárað borðspil](myndir/bordspil.jpg) *vantar*

### Rafeindabúnaður (ESP32 og tengingar)
![Tengingar og ESP32 inní kassa](myndir/esp32_tengingar.jpg) *vantar*

---

## Myndband af spilavirkni
Hér má sjá stutt myndband sem sýnir hvernig spilið virkar í raun:
* [Horfa á myndband af spilavirkni](myndbond/spilavirkni.mp4) *vantar*

---

## Hönnunarskrár

### 2D Hönnun (Inkscape)
* [Borðspil - laserskurður/prentun (.svg)](Bordspil_lok(235x400).svg)
