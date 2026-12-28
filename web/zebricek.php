<?php
// Žebříček - nejlepší hráči a hledání podle přezdívky
require "database.php";

if ($db == null) {
    exit("Nejde se připojit k databázi. <a href='index.php'>Zpět na úvod</a>");
}

$hledat = trim($_GET["hledat"] ?? "");
$hraci = nacti_zebricek($db, $hledat);
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Had - žebříček</title>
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

    <h1>Žebříček</h1>
    <p>10 nejlepších hráčů podle nejvyššího skóre.</p>

    <form method="get">
        <label for="hledat">Hledat hráče</label>
        <input type="text" id="hledat" name="hledat" value="<?= htmlspecialchars($hledat) ?>">
        <button type="submit">Hledat</button>
    </form>

    <?php if (count($hraci) == 0) { ?>
        <p>Nikdo se nenašel.</p>
    <?php } else { ?>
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
    <?php } ?>
</body>
</html>
