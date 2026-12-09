Hra:

Hra se nejspíš bude jmenovat Whack a mole!.

Cílem bude zmlátit co největší počet krtků v určitém čase.

Základ hry:

- Tlačítko Start spustí hru s polem 3x3.
- Tlačítko Settings umožňuje nastavit délku hry na 20, 30 nebo 45 sekund.
- V jednu chvíli se zobrazuje max. jeden krtek.
- Kliknutí na krtka přidá bod. Pokuď se netrefíš krtek odejde.
- Esc = pause menu / main menu.
- Skóre je zatím pouze pro aktuální hru; jeho uložení do databáze bude následovat.

Další plány:

- Přidat nastavení obtížnosti a podle něj upravovat rychlost krtků.
- Napojit ukládání výsledků na databázi.


## Databáze

Databáze se jmenuje `whack_a_mole` a používá MySQL.

SQL soubory:

- `database/tabulky.sql` — vytvoření databáze a tabulek
- `database/vzory_data.sql` — alespoň tři vzorová data do každé tabulky
- `database/dotazy.sql` — SELECT dotazy a příklady UPDATE a DELETE
- `docs/diagramy/databaze_er.md` — ER diagram

Spuštění vytvoření a naplnění databáze:

```text
mysql -u <uzivatel> -p < database/tabulky.sql
mysql -u <uzivatel> -p < database/vzory_data.sql
```

### Webová část

Web používá Flask a stejnou MySQL databázi. Spusť jej ze složky `src`:

```text
pip install -r ..\requirements.txt
$env:DB_HOST = "localhost"
$env:DB_NAME = "whack_a_mole"
$env:DB_USER = "<uzivatel_databaze>"
$env:DB_PASSWORD = "<heslo_databaze>"
$env:FLASK_SECRET_KEY = "<dlouhy_nahodny_retezec>"
python web_app.py
```



Tree:

Hrach
    database
        tabulky.sql
        . . .
    docs
        diagramy
            diagram.png
            . . .
        . . .
    
    src
        assets
        app.py
        main.py
        game
            game.py
        menu
            menu.py
        . . .

    web
        web . . . 


