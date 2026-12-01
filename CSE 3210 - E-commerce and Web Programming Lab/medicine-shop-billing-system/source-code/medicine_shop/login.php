<?php
require "connect.php";
if (!empty($_SESSION["admin_id"])) { header("Location: index.php"); exit; }
$error = "";
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    check_csrf();
    $username = trim($_POST["username"] ?? "");
    $pass = $_POST["password"] ?? "";
    $stmt = mysqli_prepare($conn, "SELECT id, full_name, password FROM admins WHERE username=?");
    mysqli_stmt_bind_param($stmt, "s", $username);
    mysqli_stmt_execute($stmt);
    $result = mysqli_stmt_get_result($stmt);
    $admin = mysqli_fetch_assoc($result);
    if ($admin && password_verify($pass, $admin["password"])) {
        session_regenerate_id(true);
        $_SESSION["admin_id"] = $admin["id"];
        $_SESSION["admin_name"] = $admin["full_name"];
        header("Location: index.php"); exit;
    } else {
        $error = "Incorrect username or password.";
    }
}
?>
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Admin Login</title><link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet"><link rel="stylesheet" href="style.css"></head><body class="login-bg"><div class="login-card"><h3>Medicine Shop</h3><p class="text-muted">Administrator Login</p><?php if ($error) echo '<div class="alert alert-danger">'.e($error).'</div>'; ?><form method="post"><?php csrf_field(); ?><label class="form-label">Username</label><input class="form-control mb-3" name="username" required autofocus><label class="form-label">Password</label>
<div class="input-group mb-3">
<input class="form-control" id="loginPassword" type="password" name="password" required>
<button class="btn btn-outline-secondary password-toggle" type="button" id="togglePassword" aria-label="Show password">Show</button>
</div><button class="btn btn-primary w-100">Login</button></form><small class="text-muted d-block mt-3">Default: admin / Admin@123</small></div>
<script>
document.getElementById("togglePassword").addEventListener("click", function () {
    const field = document.getElementById("loginPassword");
    const showing = field.type === "text";
    field.type = showing ? "password" : "text";
    this.textContent = showing ? "Show" : "Hide";
    this.setAttribute("aria-label", showing ? "Show password" : "Hide password");
});
</script>
</body></html>
