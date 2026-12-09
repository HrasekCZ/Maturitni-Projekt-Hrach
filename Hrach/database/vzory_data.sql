USE whack_a_mole;

-- Min. tri vzorove zaznamy do kazde tabulky.
INSERT INTO uzivatel (jmeno, heslo_hash) VALUES
    ('Karel', 'VZOROVY_HASH_1'),
    ('Jana',  'VZOROVY_HASH_2'),
    ('Petr',  'VZOROVY_HASH_3');

INSERT INTO nastaveni (uzivatel_id, delka_hry, cela_obrazovka) VALUES
    (1, 20, FALSE),
    (2, 30, TRUE),
    (3, 45, FALSE);

INSERT INTO hra (uzivatel_id, score, delka_hry, odehrano) VALUES
    (1, 18, 20, '2026-11-20 18:10:00'),
    (2, 31, 30, '2026-11-21 19:25:00'),
    (3, 47, 45, '2026-11-22 20:40:00');

INSERT INTO tag (nazev) VALUES
    ('rychla-hra'),
    ('vysoke-skore'),
    ('zacatecnik');

INSERT INTO hra_tag (hra_id, tag_id) VALUES
    (1, 1),
    (1, 3),
    (2, 1),
    (2, 2),
    (3, 2);

