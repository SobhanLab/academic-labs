<?php
require "connect.php"; require_login();
if($_SERVER["REQUEST_METHOD"]==="POST"){
    check_csrf(); $old=$_POST["old_password"]??""; $new=$_POST["new_password"]??""; $confirm=$_POST["confirm_password"]??"";
    $id=(int)$_SESSION["admin_id"]; $stmt=mysqli_prepare($conn,"SELECT password FROM admins WHERE id=?"); mysqli_stmt_bind_param($stmt,"i",$id); mysqli_stmt_execute($stmt); $row=mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));
    if(!$row || !password_verify($old,$row["password"])) set_message("Current password is incorrect.","danger");
    elseif(strlen($new)<8) set_message("New password must contain at least 8 characters.","danger");
    elseif($new!==$confirm) set_message("New passwords do not match.","danger");
    else { $hash=password_hash($new,PASSWORD_DEFAULT); $stmt=mysqli_prepare($conn,"UPDATE admins SET password=? WHERE id=?"); mysqli_stmt_bind_param($stmt,"si",$hash,$id); mysqli_stmt_execute($stmt); set_message("Password changed successfully."); }
    header("Location: password.php"); exit;
}
page_header("Change Password");
?>
<div class="card p-4" style="max-width:600px"><form method="post"><?php csrf_field(); ?><label class="form-label">Current Password</label><input class="form-control mb-3" type="password" name="old_password" required><label class="form-label">New Password</label><input class="form-control mb-3" type="password" name="new_password" minlength="8" required><label class="form-label">Confirm New Password</label><input class="form-control mb-3" type="password" name="confirm_password" minlength="8" required><button class="btn btn-primary">Update Password</button></form></div>
<?php page_footer(); ?>
