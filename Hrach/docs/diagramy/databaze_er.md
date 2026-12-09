# ER diagram databaze Whack a Mole

```mermaid
erDiagram
    UZIVATEL ||--o{ HRA : "hraje"
    UZIVATEL ||--|| Nastaveni : "ma"
    HRA }o--o{ TAG : "hra_tag"

    UZIVATEL {
        INT id PK
        VARCHAR jmeno UK
        VARCHAR heslo_hash
        TIMESTAMP vytvoreno
    }

    Nastaveni {
        INT id PK
        INT uzivatel_id FK UK
        SMALLINT delka_hry
        BOOLEAN cela_obrazovka
    }

    HRA {
        INT id PK
        INT uzivatel_id FK
        INT score
        SMALLINT delka_hry
        TIMESTAMP odehrano
    }

    TAG {
        INT id PK
        VARCHAR nazev UK
    }

    HRA_TAG {
        INT hra_id PK_FK
        INT tag_id PK_FK
    }
```
