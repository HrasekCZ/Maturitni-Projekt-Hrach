Hra:

Hra se nejspíš bude jmenovat Whack a mole!.

Cílem bude zmlátit co největší počet krtků v určitém čase.

Základ hry:

- Tlačítko Start spustí hru s polem 3x3.
- Tlačítko Settings umožňuje nastavit délku hry na 20, 30 nebo 45 sekund.
- V jednu chvíli se zobrazuje max. jeden krtek.
- Kliknutí na krtka přidá bod. Pokuď se netrefíš krtek odejde.
- Esc = pause menu / main menu.
- Po přihlášení přes web se skóre skončené hry uloží do SQLite.

Další plány:

- Přidat nastavení obtížnosti a podle něj upravovat rychlost krtků.


## Databáze

Databáze se jmenuje `whack_a_mole` a používá SQLite 3.

SQL soubory:

- `database/tabulky.sql` — vytvoření databáze a tabulek
- `database/vzory_data.sql` — alespoň tři vzorová data do každé tabulky
- `database/dotazy.sql` — SELECT dotazy a příklady UPDATE a DELETE
- `docs/diagramy/databaze_er.md` — ER diagram

Databázový soubor je `database/whack_a_mole.db`. Webová aplikace při prvním
připojení automaticky vytvoří tabulky podle `database/tabulky.sql`.

Volitelně lze vytvořit databázi a naplnit ji vzorovými daty přímo:

```text
sqlite3 database/whack_a_mole.db < database/tabulky.sql
sqlite3 database/whack_a_mole.db < database/vzory_data.sql
```

Pokud `sqlite3` CLI není dostupné, použije se stejný SQL přes Python modul
`sqlite3`.

### Webová část

Při spuštění `main.py` se současně spustí Pygame hra a Flask web na
`http://127.0.0.1:5000`. Přihlášení přes web nastaví hráče, kterému se po
skončení hry uloží skóre do stejné SQLite databáze. Hra bez přihlášení
funguje, ale její výsledek se neuloží.

Spusť vše ze složky `src`:

```text
pip install -r ..\requirements.txt
$env:FLASK_SECRET_KEY = "<dlouhy_nahodny_retezec>"
python main.py
```

Samostatný web lze spustit příkazem `python web_app.py`.

Výchozí cesta k databázi je `database/whack_a_mole.db`. Pro jinou cestu lze
před spuštěním nastavit `DB_PATH`, například:

```text
$env:DB_PATH = "D:\data\whack_a_mole.db"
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
        current_player.py
        main.py
        game
            game.py
        menu
            menu.py
        . . .

    web
        web . . . 


