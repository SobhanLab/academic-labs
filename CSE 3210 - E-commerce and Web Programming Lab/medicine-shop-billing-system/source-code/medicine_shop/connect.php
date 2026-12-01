<?php
// Database connection: change these values only if your MySQL settings differ.
$host = "localhost";
$user = "root";
$password = "";
$database = "medicine_shop";

$conn = mysqli_connect($host, $user, $password, $database);
if (!$conn) {
    die("Database connection failed: " . mysqli_connect_error());
}
mysqli_set_charset($conn, "utf8mb4");

if (session_status() === PHP_SESSION_NONE) {
    session_start();
}

function e($value) {
    return htmlspecialchars((string)$value, ENT_QUOTES, "UTF-8");
}
function require_login() {
    if (empty($_SESSION["admin_id"])) {
        header("Location: login.php");
        exit;
    }
}
function set_message($message, $type = "success") {
    $_SESSION["flash"] = ["message" => $message, "type" => $type];
}
function show_message() {
    if (!empty($_SESSION["flash"])) {
        $f = $_SESSION["flash"];
        echo '<div class="alert '.e($f["type"]).'">'.e($f["message"]).'</div>';
        unset($_SESSION["flash"]);
    }
}
function page_header($title) {
    $page_title = $title;
    require __DIR__ . "/header.php";
    require __DIR__ . "/sidebar.php";
}
function page_footer() {
    require __DIR__ . "/footer.php";
}
function csrf_field() {
    if (empty($_SESSION["csrf"])) $_SESSION["csrf"] = bin2hex(random_bytes(32));
    echo '<input type="hidden" name="csrf" value="'.e($_SESSION["csrf"]).'">';
}
function check_csrf() {
    if ($_SERVER["REQUEST_METHOD"] === "POST") {
        if (empty($_POST["csrf"]) || empty($_SESSION["csrf"]) || !hash_equals($_SESSION["csrf"], $_POST["csrf"])) {
            die("Invalid request token. Please go back and try again.");
        }
    }
}
