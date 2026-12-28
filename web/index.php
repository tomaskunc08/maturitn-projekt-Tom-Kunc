<?php
// Úvodní stránka
session_start();
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Had</title>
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

    <h1>Had</h1>
    <?php if (isset($_SESSION["id_hrace"])) { ?>
        <p>Jsi přihlášený jako <b><?= htmlspecialchars($_SESSION["prezdivka"]) ?></b>.</p>
    <?php } ?>

    <p>Klasická hra Had. Sbíráš jablka, had roste a nesmíš narazit do zdi ani do sebe.</p>
    <p>Hrát se dá jako host, ale skóre se ukládá jen přihlášeným hráčům.
       Účet si vytvoříš na stránce <a href="registrace.html">Registrace</a>
       a stejné jméno a heslo pak zadáš ve hře.</p>

    <h2>Ukázka ze hry</h2>
    <img src="obrazky/ukazka_hry.png" alt="Ukázka ze hry">
</body>
</html>
