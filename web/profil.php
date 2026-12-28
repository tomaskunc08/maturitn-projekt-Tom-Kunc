<?php
// Profil přihlášeného hráče - výsledky, odznaky, změna přezdívky
session_start();

// nepřihlášeného pošleme na přihlášení
if (!isset($_SESSION["id_hrace"])) {
    header("Location: login.html");
    exit;
}

require "database.php";

if ($db == null) {
    exit("Nejde se připojit k databázi. <a href='index.php'>Zpět na úvod</a>");
}

$id_hrace = $_SESSION["id_hrace"];
$zprava = "";

// odhlášení
if (isset($_POST["odhlasit"])) {
    session_destroy();
    header("Location: index.php");
    exit;
}

// smazání výsledku, hráč může smazat jen svůj
if (isset($_POST["smazat"])) {
    $dotaz = $db->prepare("DELETE FROM hry WHERE id_hry = ? AND id_hrace = ?");
    $dotaz->execute([$_POST["smazat"], $id_hrace]);
    header("Location: profil.php");
    exit;
}

// změna přezdívky
if (isset($_POST["nova_prezdivka"])) {
    $nova = trim($_POST["nova_prezdivka"]);
    if (!spravna_prezdivka($nova)) {
        $zprava = "Přezdívka nemá správný tvar.";
    } else {
        try {
            $dotaz = $db->prepare("UPDATE hraci SET prezdivka = ? WHERE id_hrace = ?");
            $dotaz->execute([$nova, $id_hrace]);
            $_SESSION["prezdivka"] = $nova;
            $zprava = "Přezdívka je změněná. Ve hře se přihlašuj už s novou.";
        } catch (PDOException $chyba) {
            // přezdívka je v databázi UNIQUE
            if (strpos($chyba->getMessage(), "UNIQUE") !== false) {
                $zprava = "Tohle jméno už někdo má.";
            } else {
                $zprava = "Nejde se připojit k databázi.";
            }
        }
    }
}

// výsledky hráče od nejnovějšího
$dotaz = $db->prepare("SELECT id_hry, skore, datum, delka_hry FROM hry WHERE id_hrace = ? ORDER BY datum DESC, id_hry DESC");
$dotaz->execute([$id_hrace]);
$hry = $dotaz->fetchAll(PDO::FETCH_ASSOC);

// nejlepší skóre hráče (když ještě nehrál, je to 0)
$dotaz = $db->prepare("SELECT MAX(skore) AS rekord FROM hry WHERE id_hrace = ?");
$dotaz->execute([$id_hrace]);
$rekord = $dotaz->fetch(PDO::FETCH_ASSOC)["rekord"] ?? 0;

// žebříček všech hráčů
$hraci = nacti_zebricek($db, "");

// odznaky hráče
$dotaz = $db->prepare(
    "SELECT odznaky.nazev, odznaky.popis
     FROM odznaky
     JOIN hraci_odznaky ON hraci_odznaky.id_odznaku = odznaky.id_odznaku
     WHERE hraci_odznaky.id_hrace = ?
     ORDER BY odznaky.id_odznaku"
);
$dotaz->execute([$id_hrace]);
$odznaky = $dotaz->fetchAll(PDO::FETCH_ASSOC);
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Had - profil</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <!-- navigační lišta -->
    <nav>
        <a href="index.php">Úvod</a>
        <a href="pravidla.html">Pravidla</a>
        <a href="zebricek.php">Žebříček</a>
        <a href="o_projektu.html">O projektu</a>
        <a href="profil.php">Profil</a>
        <a href="login.html">Přihlášení</a>
        <a href="registrace.html">Registrace</a>
    </nav>

    <h1>Profil: <?= htmlspecialchars($_SESSION["prezdivka"]) ?></h1>
    <form method="post">
        <button type="submit" name="odhlasit">Odhlásit se</button>
    </form>

    <h2>Moje nejlepší skóre: <?= $rekord ?></h2>

    <h2>Žebříček</h2>
    <table>
        <tr><th>Hráč</th><th>Nejvyšší skóre</th><th>Odehrané hry</th></tr>
        <?php foreach ($hraci as $hrac) { ?>
            <tr>
                <td><?= htmlspecialchars($hrac["prezdivka"]) ?></td>
                <td><?= $hrac["rekord"] ?></td>
                <td><?= $hrac["pocet_her"] ?></td>
            </tr>
        <?php } ?>
    </table>

    <h2>Moje výsledky</h2>
    <?php if (count($hry) == 0) { ?>
        <p>Zatím nemáš žádnou odehranou hru.</p>
    <?php } else { ?>
        <table>
            <tr><th>Datum</th><th>Skóre</th><th>Čas</th><th></th></tr>
            <?php foreach ($hry as $hra) { ?>
                <tr>
                    <td><?= date("j. n. Y H:i", strtotime($hra["datum"])) ?></td>
                    <td><?= $hra["skore"] ?></td>
                    <td><?= $hra["delka_hry"] ?> s</td>
                    <td>
                        <form method="post">
                            <button type="submit" name="smazat" value="<?= $hra["id_hry"] ?>">Smazat</button>
                        </form>
                    </td>
                </tr>
            <?php } ?>
        </table>
    <?php } ?>

    <h2>Moje odznaky</h2>
    <?php if (count($odznaky) == 0) { ?>
        <p>Zatím nemáš žádný odznak.</p>
    <?php } else { ?>
        <ul>
            <?php foreach ($odznaky as $odznak) { ?>
                <li><b><?= htmlspecialchars($odznak["nazev"]) ?></b> - <?= htmlspecialchars($odznak["popis"]) ?></li>
            <?php } ?>
        </ul>
    <?php } ?>

    <h2>Změna přezdívky</h2>
    <form method="post">
        <label for="nova_prezdivka">Nová přezdívka (3 až 15 znaků, písmena bez háčků a čárek, čísla a _)</label>
        <input type="text" id="nova_prezdivka" name="nova_prezdivka" maxlength="15" required>
        <button type="submit">Změnit</button>
    </form>
    <p><?= $zprava ?></p>
</body>
</html>
