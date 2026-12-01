<?php
require "connect.php"; require_login();
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    check_csrf();
    $action = $_POST["action"] ?? "";
    $name = trim($_POST["name"] ?? "");
    if ($action === "save" && $name !== "") {
        $id = (int)($_POST["id"] ?? 0);
        if ($id) {
            $stmt = mysqli_prepare($conn, "UPDATE categories SET name=? WHERE id=?");
            mysqli_stmt_bind_param($stmt, "si", $name, $id);
        } else {
            $stmt = mysqli_prepare($conn, "INSERT INTO categories(name) VALUES(?)");
            mysqli_stmt_bind_param($stmt, "s", $name);
        }
        if (mysqli_stmt_execute($stmt)) set_message("Category saved."); else set_message("Could not save category. Name may already exist.", "danger");
    } elseif ($action === "delete") {
        $id = (int)$_POST["id"];
        $stmt = mysqli_prepare($conn, "DELETE FROM categories WHERE id=?");
        mysqli_stmt_bind_param($stmt, "i", $id);
        if (mysqli_stmt_execute($stmt)) set_message("Category deleted."); else set_message("Category is in use and cannot be deleted.", "danger");
    }
    header("Location: category.php"); exit;
}
page_header("Category Management");
$edit = null;
if (isset($_GET["edit"])) { $id=(int)$_GET["edit"]; $r=mysqli_query($conn,"SELECT * FROM categories WHERE id=$id"); $edit=mysqli_fetch_assoc($r); }
$rows = mysqli_query($conn, "SELECT c.*, COUNT(m.id) AS medicine_count FROM categories c LEFT JOIN medicines m ON m.category_id=c.id GROUP BY c.id ORDER BY c.name");
?>
<div class="card p-3 mb-4"><h5><?= $edit ? "Edit Category" : "Add Category" ?></h5><form method="post" class="row g-2"><?php csrf_field(); ?><input type="hidden" name="action" value="save"><input type="hidden" name="id" value="<?=e($edit["id"] ?? 0)?>"><div class="col-md-8"><input class="form-control" name="name" placeholder="Category name" value="<?=e($edit["name"] ?? "")?>" required></div><div class="col-md-4"><button class="btn btn-primary">Save</button> <a class="btn btn-secondary" href="category.php">Clear</a></div></form></div>
<div class="table-responsive"><table class="table table-striped"><tr><th>Name</th><th>Medicines</th><th>Action</th></tr><?php while($row=mysqli_fetch_assoc($rows)): ?><tr><td><?=e($row["name"])?></td><td><?=e($row["medicine_count"])?></td><td><a class="btn btn-sm btn-outline-primary" href="?edit=<?=$row["id"]?>">Edit</a> <form method="post" class="d-inline" onsubmit="return confirm('Delete this category?')"><?php csrf_field(); ?><input type="hidden" name="action" value="delete"><input type="hidden" name="id" value="<?=$row["id"]?>"><button class="btn btn-sm btn-outline-danger">Delete</button></form></td></tr><?php endwhile; ?></table></div>
<?php page_footer(); ?>
