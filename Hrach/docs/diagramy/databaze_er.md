# ER diagram databaze Whack a Mole (SQLite 3)

```mermaid
erDiagram
    UZIVATEL ||--o{ HRA : "hraje"
    UZIVATEL ||--|| Nastaveni : "ma"
    HRA }o--o{ TAG : "hra_tag"

    UZIVATEL {
        INTEGER id PK
        TEXT jmeno UK
        TEXT heslo_hash
        TIMESTAMP vytvoreno
    }

    Nastaveni {
        INTEGER id PK
        INTEGER uzivatel_id FK UK
        SMALLINT delka_hry
        BOOLEAN cela_obrazovka
    }

    HRA {
        INTEGER id PK
        INTEGER uzivatel_id FK
        INT score
        SMALLINT delka_hry
        TIMESTAMP odehrano
    }

    TAG {
        INTEGER id PK
        TEXT nazev UK
    }

    HRA_TAG {
        INTEGER hra_id PK_FK
        INTEGER tag_id PK_FK
    }
```
