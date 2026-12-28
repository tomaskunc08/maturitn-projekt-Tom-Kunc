<?php
// Ověří přihlášení, posílá sem formulář z login.html
session_start();
require "database.php";

$zprava = "";

if ($db == null) {
    $zprava = "Nejde se připojit k databázi.";
} elseif ($_SERVER["REQUEST_METHOD"] != "POST") {
    // někdo otevřel tenhle soubor přímo, pošleme ho na formulář
    header("Location: login.html");
    exit;
} else {
    $prezdivka = trim($_POST["prezdivka"] ?? "");
    // v databázi není heslo, ale jen jeho hash (stejný používá hra)
    $heslo_hash = hash("sha256", $_POST["heslo"] ?? "");

    $dotaz = $db->prepare("SELECT id_hrace, prezdivka FROM hraci WHERE prezdivka = ? AND heslo = ?");
    $dotaz->execute([$prezdivka, $heslo_hash]);
    $hrac = $dotaz->fetch(PDO::FETCH_ASSOC);

    if ($hrac) {
        // zapamatujeme si, kdo je přihlášený
        session_regenerate_id(true);
        $_SESSION["id_hrace"] = $hrac["id_hrace"];
        $_SESSION["prezdivka"] = $hrac["prezdivka"];
        header("Location: profil.php");
        exit;
    }
    $zprava = "Špatné jméno nebo heslo.";
}
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Had - přihlášení</title>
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

    <h1>Přihlášení</h1>
    <p><?= $zprava ?></p>
    <p><a href="login.html">Zkusit znovu</a></p>
</body>
</html>
