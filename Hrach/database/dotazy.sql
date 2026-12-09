USE whack_a_mole;

-- Cteni vsech uzivatelu podle jmena.
SELECT id, jmeno, vytvoreno
FROM uzivatel
ORDER BY jmeno;

-- JOIN: hrac, jeho hra a nastaveni.
SELECT u.jmeno,
       h.score,
       h.delka_hry,
       h.odehrano,
       n.cela_obrazovka
FROM uzivatel AS u
JOIN hra AS h ON h.uzivatel_id = u.id
JOIN nastaveni AS n ON n.uzivatel_id = u.id
ORDER BY h.score DESC;

-- WHERE a ORDER BY: jedine hry nad 20 bodu.
SELECT u.jmeno, h.score, h.delka_hry
FROM hra AS h
JOIN uzivatel AS u ON u.id = h.uzivatel_id
WHERE h.score > 20
ORDER BY h.score DESC;

-- GROUP BY: prumerne a nejvyssi skore kazdeho hrace.
SELECT u.jmeno,
       COUNT(h.id) AS pocet_her,
       AVG(h.score) AS prumerne_skore,
       MAX(h.score) AS nejvyssi_skore
FROM uzivatel AS u
LEFT JOIN hra AS h ON h.uzivatel_id = u.id
GROUP BY u.id, u.jmeno
ORDER BY nejvyssi_skore DESC;

-- LIKE: vyhledani jmen obsahujicich "a".
SELECT id, jmeno
FROM uzivatel
WHERE jmeno LIKE '%a%'
ORDER BY jmeno;

-- JOIN pres M:N vazebni tabulku.
SELECT h.id AS hra_id,
       u.jmeno,
       h.score,
       t.nazev AS tag
FROM hra AS h
JOIN uzivatel AS u ON u.id = h.uzivatel_id
JOIN hra_tag AS ht ON ht.hra_id = h.id
JOIN tag AS t ON t.id = ht.tag_id
ORDER BY h.score DESC, t.nazev;

-- UPDATE: nejdriv odpovidajici SELECT, pote uprava jednoho zaznamu.
SELECT id, delka_hry, cela_obrazovka
FROM nastaveni
WHERE uzivatel_id = 1;

UPDATE nastaveni
SET delka_hry = 30,
    cela_obrazovka = TRUE
WHERE uzivatel_id = 1;

-- DELETE: nejdriv odpovidajici SELECT, pote mozna mazaci operace.
-- DELETE FROM hra
-- WHERE uzivatel_id = 3 AND score < 0;
