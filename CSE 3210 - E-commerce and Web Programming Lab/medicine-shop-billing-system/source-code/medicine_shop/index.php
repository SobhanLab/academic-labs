<?php
require "connect.php";
require_login();
page_header("Dashboard");

$today = date("Y-m-d");
$q = mysqli_query($conn, "SELECT COALESCE(SUM(total - discount),0) AS amount FROM sales WHERE DATE(sale_date)='$today'");
$todaySales = mysqli_fetch_assoc($q)["amount"];
$categoryCounts = mysqli_query($conn, "SELECT c.name, COUNT(m.id) AS medicine_count FROM categories c LEFT JOIN medicines m ON m.category_id=c.id GROUP BY c.id ORDER BY c.name");
$q = mysqli_query($conn, "SELECT COUNT(*) AS n FROM medicines WHERE stock <= reorder_level");
$lowStock = mysqli_fetch_assoc($q)["n"];
$q = mysqli_query($conn, "SELECT COUNT(*) AS n FROM medicines WHERE expiry_date < '$today'");
$expired = mysqli_fetch_assoc($q)["n"];
$soon = date("Y-m-d", strtotime("+60 days"));
$q = mysqli_query($conn, "SELECT COUNT(*) AS n FROM medicines WHERE expiry_date BETWEEN '$today' AND '$soon'");
$expiring = mysqli_fetch_assoc($q)["n"];
$q = mysqli_query($conn, "SELECT COALESCE(SUM(total - discount),0) AS revenue, COALESCE(SUM(total_cost),0) AS cost FROM sales WHERE DATE(sale_date)='$today'");
$profitRow = mysqli_fetch_assoc($q);
$todayProfit = $profitRow["revenue"] - $profitRow["cost"];
?>
<div class="row g-3">
 <div class="col-md-3"><div class="stat-card"><span>Today's Sales</span><h3>৳<?=number_format($todaySales,2)?></h3></div></div>
 <div class="col-md-3"><div class="stat-card"><span>Today's Profit</span><h3>৳<?=number_format($todayProfit,2)?></h3></div></div>
 <div class="col-md-3"><div class="stat-card"><span>Low Stock Medicines</span><h3><?=e($lowStock)?></h3></div></div>
 <div class="col-md-3"><div class="stat-card"><span>Expired Medicines</span><h3><?=e($expired)?></h3></div></div>
</div>
<div class="card p-3 mt-4"><h5>Medicine Count per Category</h5><div class="table-responsive"><table class="table table-sm mb-0"><thead><tr><th>Category</th><th>Medicine Products</th></tr></thead><tbody><?php while($cc=mysqli_fetch_assoc($categoryCounts)): ?><tr><td><?=e($cc["name"])?></td><td><?=e($cc["medicine_count"])?></td></tr><?php endwhile; ?></tbody></table></div></div>
<div class="alert alert-warning mt-4">Expiry alert: <b><?=e($expiring)?></b> medicine(s) will expire within the next 60 days.</div>
<div class="mt-4"><a class="btn btn-primary" href="billing.php">Create New Bill</a> <a class="btn btn-outline-primary" href="medicine.php">Manage Medicines</a></div>
<?php page_footer(); ?>
