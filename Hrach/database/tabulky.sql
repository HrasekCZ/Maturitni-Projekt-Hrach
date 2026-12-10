-- Databáze projektu Whack a Mole
-- SQLite 3

PRAGMA foreign_keys = ON;

-- Uzivatele aplikace. heslo_hash nesmi obsahovat plaintext heslo.
CREATE TABLE IF NOT EXISTS uzivatel (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jmeno VARCHAR(50) NOT NULL UNIQUE,
    heslo_hash VARCHAR(255) NOT NULL,
    vytvoreno TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Jedno nastaveni patri vzdy jen jednomu uzivateli (1:1).
CREATE TABLE IF NOT EXISTS nastaveni (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    uzivatel_id INT NOT NULL UNIQUE,
    delka_hry SMALLINT NOT NULL DEFAULT 30,
    cela_obrazovka BOOLEAN NOT NULL DEFAULT FALSE,
    CONSTRAINT chk_nastaveni_delka
        CHECK (delka_hry IN (20, 30, 45)),
    CONSTRAINT fk_nastaveni_uzivatel
        FOREIGN KEY (uzivatel_id)
        REFERENCES uzivatel(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

-- Jedna hra patri jednomu uzivateli (1:N).
CREATE TABLE IF NOT EXISTS hra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    uzivatel_id INT NOT NULL,
    score INT NOT NULL DEFAULT 0,
    delka_hry SMALLINT NOT NULL,
    odehrano TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_hra_score
        CHECK (score >= 0),
    CONSTRAINT chk_hra_delka
        CHECK (delka_hry IN (20, 30, 45)),
    CONSTRAINT fk_hra_uzivatel
        FOREIGN KEY (uzivatel_id)
        REFERENCES uzivatel(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

-- Kategorie/tagy mohou byt prirazeny vice hrám.
CREATE TABLE IF NOT EXISTS tag (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nazev VARCHAR(50) NOT NULL UNIQUE
);

-- Vazebni tabulka mezi hra a tag (M:N).
CREATE TABLE IF NOT EXISTS hra_tag (
    hra_id INT NOT NULL,
    tag_id INT NOT NULL,
    PRIMARY KEY (hra_id, tag_id),
    CONSTRAINT fk_hra_tag_hra
        FOREIGN KEY (hra_id)
        REFERENCES hra(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT fk_hra_tag_tag
        FOREIGN KEY (tag_id)
        REFERENCES tag(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

