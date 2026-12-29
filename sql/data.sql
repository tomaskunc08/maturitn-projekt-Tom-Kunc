-- Vzorová data, spouští se po schema.sql
-- Všichni tři hráči mají heslo: heslo123 (uložený je jeho SHA-256 hash)

INSERT INTO hraci (id_hrace, prezdivka, heslo) VALUES
(1, 'adam', 'b4240791ce0be7b92ddd5091ae67234e5dff778e786dc0a3cb9846af0cf8b653'),
(2, 'bara', 'b4240791ce0be7b92ddd5091ae67234e5dff778e786dc0a3cb9846af0cf8b653'),
(3, 'cyril', 'b4240791ce0be7b92ddd5091ae67234e5dff778e786dc0a3cb9846af0cf8b653');

INSERT INTO odznaky (id_odznaku, nazev, popis) VALUES
(1, 'První hra', 'Odehrání první hry'),
(2, 'Začátečník', 'Získání 50 bodů'),
(3, 'Pokročilý', 'Získání 100 bodů');

INSERT INTO hry (id_hrace, skore, delka_hry) VALUES
(1, 30, 25),
(2, 60, 48),
(3, 120, 95);

INSERT INTO hraci_odznaky (id_hrace, id_odznaku) VALUES
(1, 1),
(2, 1), (2, 2),
(3, 1), (3, 2), (3, 3);
