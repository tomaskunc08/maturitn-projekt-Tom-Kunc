<?php
// Vytvoří účet, posílá sem formulář z registrace.html
require "database.php";

$zprava = "";
$hotovo = false;

if ($db == null) {
    $zprava = "Nejde se připojit k databázi.";
} elseif ($_SERVER["REQUEST_METHOD"] != "POST") {
    // někdo otevřel tenhle soubor přímo, pošleme ho na formulář
    header("Location: registrace.html");
    exit;
} else {
    $prezdivka = trim($_POST["prezdivka"] ?? "");
    $heslo = $_POST["heslo"] ?? "";
    $heslo2 = $_POST["heslo2"] ?? "";

    // kontrola vyplněných údajů
    if (!spravna_prezdivka($prezdivka)) {
        $zprava = "Username nemá správný tvar.";
    } elseif (preg_match("/^.{5,30}$/us", $heslo) != 1) {
        $zprava = "Heslo musí mít 5 až 30 znaků.";
    } elseif ($heslo != $heslo2) {
        $zprava = "Hesla nejsou stejná.";
    } else {
        // do databáze uložíme jen hash hesla
        $heslo_hash = hash("sha256", $heslo);
        try {
            $dotaz = $db->prepare("INSERT INTO hraci (prezdivka, heslo) VALUES (?, ?)");
            $dotaz->execute([$prezdivka, $heslo_hash]);
            $hotovo = true;
            $zprava = "Účet je vytvořený. Můžeš se přihlásit tady i ve hře.";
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
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Had - registrace</title>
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

    <h1>Registrace</h1>
    <p><?= $zprava ?></p>
    <?php if ($hotovo) { ?>
        <p><a href="login.html">Přihlásit se</a></p>
    <?php } else { ?>
        <p><a href="registrace.html">Zkusit znovu</a></p>
    <?php } ?>
</body>
</html>
