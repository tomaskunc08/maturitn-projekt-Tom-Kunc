-- Tabulky podle návrhu hry
-- Hra nebo web je spustí samy, když databáze ještě neexistuje

CREATE TABLE hraci (
    id_hrace INTEGER PRIMARY KEY AUTOINCREMENT,
    prezdivka VARCHAR(15) NOT NULL UNIQUE COLLATE NOCASE, -- NOCASE = nezáleží na velikosti písmen
    heslo CHAR(64) NOT NULL -- SHA-256 hash hesla
);

CREATE TABLE hry (
    id_hry INTEGER PRIMARY KEY AUTOINCREMENT,
    id_hrace INT NOT NULL,
    skore INT NOT NULL DEFAULT 0,
    datum DATETIME NOT NULL DEFAULT (datetime('now', 'localtime')),
    delka_hry INT NOT NULL DEFAULT 0, -- v sekundách
    FOREIGN KEY (id_hrace) REFERENCES hraci(id_hrace)
);

CREATE TABLE odznaky (
    id_odznaku INTEGER PRIMARY KEY AUTOINCREMENT,
    nazev VARCHAR(30) NOT NULL UNIQUE,
    popis VARCHAR(100) NOT NULL
);

CREATE TABLE hraci_odznaky (
    id_hrace INT NOT NULL,
    id_odznaku INT NOT NULL,
    PRIMARY KEY (id_hrace, id_odznaku),
    FOREIGN KEY (id_hrace) REFERENCES hraci(id_hrace),
    FOREIGN KEY (id_odznaku) REFERENCES odznaky(id_odznaku)
);
