<?php
require "connect.php"; require_login();
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    check_csrf();
    $id=(int)($_POST["id"] ?? 0); $name=trim($_POST["name"] ?? ""); $generic=trim($_POST["generic_name"] ?? "");
    $cat=(int)($_POST["category_id"] ?? 0); $unit=trim($_POST["unit"] ?? "pcs");
    $cost=(float)($_POST["cost_price"] ?? 0); $price=(float)($_POST["selling_price"] ?? 0); $mrp=(float)($_POST["mrp"] ?? 0);
    $stock=(int)($_POST["stock"] ?? 0); $reorder=(int)($_POST["reorder_level"] ?? 0); $expiry=$_POST["expiry_date"] ?? "";
    if ($name==="" || $generic==="" || !$cat || $expiry==="" || $cost<0 || $price<0 || $mrp<0 || $stock<0 || $reorder<0) set_message("Please enter valid medicine information.", "danger");
    else {
        $mrpWarning = ($price > $mrp);
        if ($id) {
            $stmt=mysqli_prepare($conn,"UPDATE medicines SET name=?,generic_name=?,category_id=?,unit=?,cost_price=?,selling_price=?,mrp=?,stock=?,reorder_level=?,expiry_date=? WHERE id=?");
            mysqli_stmt_bind_param($stmt,"ssisdddiisi",$name,$generic,$cat,$unit,$cost,$price,$mrp,$stock,$reorder,$expiry,$id);
        } else {
            $stmt=mysqli_prepare($conn,"INSERT INTO medicines(name,generic_name,category_id,unit,cost_price,selling_price,mrp,stock,reorder_level,expiry_date) VALUES(?,?,?,?,?,?,?,?,?,?)");
            mysqli_stmt_bind_param($stmt,"ssisdddiis",$name,$generic,$cat,$unit,$cost,$price,$mrp,$stock,$reorder,$expiry);
        }
        if (mysqli_stmt_execute($stmt)) {
            if ($mrpWarning) set_message("Medicine saved. Warning: selling price is higher than the printed MRP.", "warning");
            else set_message("Medicine saved.");
        } else set_message("Could not save medicine.", "danger");
    }
    header("Location: medicine.php"); exit;
}
if (isset($_GET["delete"])) { $id=(int)$_GET["delete"]; mysqli_query($conn,"DELETE FROM medicines WHERE id=$id"); set_message("Medicine deleted (if it was not used in a sale)."); header("Location: medicine.php"); exit; }
page_header("Medicine Management");
$edit=null;
if(isset($_GET["edit"])){ $id=(int)$_GET["edit"]; $r=mysqli_query($conn,"SELECT * FROM medicines WHERE id=$id"); $edit=mysqli_fetch_assoc($r); }
$cats=mysqli_query($conn,"SELECT * FROM categories ORDER BY name");
$search=trim($_GET["search"] ?? ""); $filter=(int)($_GET["category"] ?? 0);
$sql="SELECT m.*,c.name AS category_name FROM medicines m JOIN categories c ON c.id=m.category_id WHERE 1";
if($search!==""){ $s=mysqli_real_escape_string($conn,$search); $sql.=" AND (m.name LIKE '%$s%' OR m.generic_name LIKE '%$s%')"; }
if($filter){$sql.=" AND m.category_id=$filter";}
$sql.=" ORDER BY m.name"; $rows=mysqli_query($conn,$sql);
?>
<div class="card p-3 mb-4"><h5><?= $edit ? "Edit Medicine" : "Add Medicine" ?></h5><form method="post" class="row g-2"><?php csrf_field(); ?><input type="hidden" name="id" value="<?=e($edit["id"]??0)?>">
<?php
$fields=[["name","Medicine Name","text"],["generic_name","Generic Name","text"],["unit","Unit (pcs/strip/bottle)","text"],["cost_price","Cost Price","number"],["selling_price","Selling Price","number"],["mrp","Printed MRP","number"],["stock","Stock","number"],["reorder_level","Reorder Level","number"],["expiry_date","Expiry Date","date"]];
foreach($fields as $f): ?><div class="col-md-4"><label class="form-label"><?=e($f[1])?></label><input class="form-control" name="<?=e($f[0])?>" type="<?=e($f[2])?>" <?=in_array($f[0],["cost_price","selling_price","mrp"])?'step="0.01" min="0"':' '?> <?=in_array($f[0],["stock","reorder_level"])?'step="1" min="0"':''?> value="<?=e($edit[$f[0]]??"")?>" required></div><?php endforeach; ?>
<div class="col-md-4"><label class="form-label">Category</label><select class="form-select" name="category_id" required><option value="">Select</option><?php mysqli_data_seek($cats,0); while($c=mysqli_fetch_assoc($cats)): ?><option value="<?=$c["id"]?>" <?=($edit["category_id"]??0)==$c["id"]?"selected":""?>><?=e($c["name"])?></option><?php endwhile; ?></select></div>
<div class="col-12"><button class="btn btn-primary">Save Medicine</button> <a href="medicine.php" class="btn btn-secondary">Clear</a><small class="text-muted ms-2">Warning will appear if selling price is higher than printed MRP.</small></div></form></div>
<form class="row g-2 mb-3"><div class="col-md-6"><input class="form-control" name="search" placeholder="Search medicine / generic name" value="<?=e($search)?>"></div><div class="col-md-4"><select class="form-select" name="category"><option value="0">All categories</option><?php $c2=mysqli_query($conn,"SELECT * FROM categories ORDER BY name"); while($c=mysqli_fetch_assoc($c2)): ?><option value="<?=$c["id"]?>" <?=$filter==$c["id"]?"selected":""?>><?=e($c["name"])?></option><?php endwhile; ?></select></div><div class="col-md-2"><button class="btn btn-outline-primary w-100">Search</button></div></form>
<div class="table-responsive"><table class="table table-striped"><tr><th>Medicine</th><th>Category</th><th>Cost</th><th>Sell / MRP</th><th>Stock</th><th>Expiry</th><th>Action</th></tr><?php while($m=mysqli_fetch_assoc($rows)): ?><tr><td><?=e($m["name"])?><br><small><?=e($m["generic_name"])?></small></td><td><?=e($m["category_name"])?></td><td><?=number_format($m["cost_price"],2)?></td><td><?=number_format($m["selling_price"],2)?> / <?=number_format($m["mrp"],2)?></td><td><?=e($m["stock"])?></td><td><?=e($m["expiry_date"])?></td><td><a class="btn btn-sm btn-outline-primary" href="?edit=<?=$m["id"]?>">Edit</a> <a class="btn btn-sm btn-outline-danger" onclick="return confirm('Delete medicine?')" href="?delete=<?=$m["id"]?>">Delete</a></td></tr><?php endwhile; ?></table></div>
<?php page_footer(); ?>
