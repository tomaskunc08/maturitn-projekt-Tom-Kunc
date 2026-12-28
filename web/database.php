<?php
// Připojení k databázi, používají ho ostatní stránky

// celá databáze je jeden soubor, stejný používá i hra
$slozka = __DIR__ . "/../sql/";

try {
    // když se něco v databázi nepovede, vznikne výjimka
    $db = new PDO("sqlite:" . $slozka . "had.db");
    // SQLite kontroluje cizí klíče, jen když se to zapne
    $db->exec("PRAGMA foreign_keys = ON");

    // při prvním spuštění tabulky ještě neexistují, vytvoří se ze souborů ve složce sql
    $tabulka = $db->query("SELECT name FROM sqlite_master WHERE name = 'hraci'")->fetch();
    if (!$tabulka) {
        $skript = file_get_contents($slozka . "schema.sql") . file_get_contents($slozka . "data.sql");
        // BEGIN a COMMIT = provede se buď všechno, nebo nic
        $db->exec("BEGIN;" . $skript . "COMMIT;");
    }
} catch (PDOException $chyba) {
    // stránka se ukáže i bez databáze, jen napíše zprávu
    $db = null;
}

// Zkontroluje, že přezdívka má 3 až 15 znaků a jen písmena, čísla a _
function spravna_prezdivka($prezdivka)
{
    return preg_match("/^[a-zA-Z0-9_]{3,15}$/", $prezdivka) == 1;
}

// Vrátí 10 nejlepších hráčů, jejichž přezdívka obsahuje hledaný text
function nacti_zebricek($db, $hledat)
{
    // znaky %, _ a \ se berou doslova, ne jako zástupné znaky pro LIKE
    $escapovano = str_replace(["\\", "%", "_"], ["\\\\", "\\%", "\\_"], $hledat);
    $vzor = "%" . $escapovano . "%";
    // ke každému hráči najdeme jeho nejvyšší skóre a počet her
    $dotaz = $db->prepare(
        "SELECT hraci.prezdivka, MAX(hry.skore) AS rekord, COUNT(*) AS pocet_her
         FROM hraci
         JOIN hry ON hry.id_hrace = hraci.id_hrace
         WHERE hraci.prezdivka LIKE ? ESCAPE '\\'
         GROUP BY hraci.id_hrace, hraci.prezdivka
         ORDER BY rekord DESC, hraci.prezdivka
         LIMIT 10"
    );
    $dotaz->execute([$vzor]);
    return $dotaz->fetchAll(PDO::FETCH_ASSOC);
}
