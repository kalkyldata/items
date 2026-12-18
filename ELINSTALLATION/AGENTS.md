# ELINSTALLATION

Kalkylartiklar för elentreprenader i Kalkyldata (kalkyldata.se). En JSON-fil är en kalkylartikel. Mappen beskriver arbetet, filnamnet är en slug av benämningen.

Det här är katalogen `ELINSTALLATION` i https://github.com/kalkyldata/items. Formatet ägs av docs-sajten. Ändra inte fältnamn och hitta inte på arbetskoder eller E-nummer.

## Filer för den som arbetar med artiklarna

`AGENTS.md` och `.cursor/rules/` är avsiktligt spårade i git, utom `produktbilder.mdc`. Den filen ligger kvar på datorn och är gitignorerad, så instruktionen för att hämta bilder inte syns publikt. Övriga regler är inte byggartefakter. Den som klonar repot får samma arbetsregler som används här, oavsett om arbetet görs i Cursor eller av en annan assistent som läser `AGENTS.md`.

| Fil | När den används |
| --- | --- |
| `AGENTS.md` | Översikt, källor och arbetsordning. Läs den först. |
| `.cursor/rules/kalkyldata-begrepp.mdc` | Alltid, i Cursor. Begrepp, nivåer och hur tid och material räknas. |
| `.cursor/rules/kalkylartikel-json.mdc` | När en `*.json`-fil är öppen i Cursor. Fält, filnamn, uppslag och kommentarer. |
| `.cursor/rules/check-json-innan-push.mdc` | Alltid. Kör `python check_json.py --items-root ELINSTALLATION` från rotmappen `items` innan push, och påminn om det. |
| `.cursor/rules/produktbilder.mdc` | Lokal fil, gitignorerad. När nya kalkylartiklar skapas eller produktbilder saknas. |

Reglerna upprepar bara det som behövs för att skriva en korrekt fil. Docs-sajten är källan om något i reglerna och sajten säger olika saker. Uppdatera då regeln så att den följer sajten.

## Innan du ändrar en artikel

1. Läs `.cursor/rules/`.
2. Behåll befintliga sökord, kommentarer och reservvärden om uppgiften inte uttryckligen gäller dem. Tillverkare i prislistan behöver inte vara ifylld. Välj det E-nummer som finns hos så många grossister som möjligt.
3. Håll `itm_comments` kort. Bara det som inte framgår av artikeln, eller ett förtydligande. Ange inte reservpris för `SV-ENR`. `itm_name`, `itm_description` och `itm_keywords` söks tillsammans. Upprepa inte i sökorden sådant som redan står i namn eller beskrivning. Högst ett par extra sökord som en elektriker använder.
4. Kontrollera JSON mot https://kalkyldata.github.io/docs-kalkyldata/avancerat/validera-json/

## Källor

- Format: https://kalkyldata.github.io/docs-kalkyldata/avancerat/json-format/
- Översikt: https://kalkyldata.github.io/docs-kalkyldata/avancerat/json-oversikt/
- Kommentarer: https://kalkyldata.github.io/docs-kalkyldata/avancerat/json-kommentarer/
- Mappar och filnamn: https://kalkyldata.github.io/docs-kalkyldata/avancerat/github-bidrag/
- Terminologi: https://kalkyldata.github.io/docs-kalkyldata/referens/terminologi/
- Beräkning: https://kalkyldata.github.io/docs-kalkyldata/referens/berakningsregler/
- Tid och pris: https://kalkyldata.github.io/docs-kalkyldata/referens/prislistor-och-tidlistor/

`kdx/1` och ersättningsregler hör till appen, inte till de här filerna.
