-- Databáze projektu Whack a Mole
-- MySQL / MariaDB

DROP DATABASE IF EXISTS whack_a_mole;
CREATE DATABASE whack_a_mole
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_czech_ci;

USE whack_a_mole;

-- Uzivatele aplikace. heslo_hash nesmi obsahovat plaintext heslo.
CREATE TABLE uzivatel (
    id INT AUTO_INCREMENT PRIMARY KEY,
    jmeno VARCHAR(50) NOT NULL UNIQUE,
    heslo_hash VARCHAR(255) NOT NULL,
    vytvoreno TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE = InnoDB;

-- Jedno nastaveni patri vzdy jen jednomu uzivateli (1:1).
CREATE TABLE nastaveni (
    id INT AUTO_INCREMENT PRIMARY KEY,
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
) ENGINE = InnoDB;

-- Jedna hra patri jednomu uzivateli (1:N).
CREATE TABLE hra (
    id INT AUTO_INCREMENT PRIMARY KEY,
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
) ENGINE = InnoDB;

-- Kategorie/tagy mohou byt prirazeny vice hrám.
CREATE TABLE tag (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nazev VARCHAR(50) NOT NULL UNIQUE
) ENGINE = InnoDB;

-- Vazebni tabulka mezi hra a tag (M:N).
CREATE TABLE hra_tag (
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
) ENGINE = InnoDB;

