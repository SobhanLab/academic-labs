<?php
require "connect.php"; require_login(); page_header("Sales History");
$from=$_GET["from"] ?? date("Y-m-01"); $to=$_GET["to"] ?? date("Y-m-d");
$stmt=mysqli_prepare($conn,"SELECT s.*,a.full_name FROM sales s JOIN admins a ON a.id=s.admin_id WHERE DATE(s.sale_date) BETWEEN ? AND ? ORDER BY s.sale_date DESC");
mysqli_stmt_bind_param($stmt,"ss",$from,$to); mysqli_stmt_execute($stmt); $rows=mysqli_stmt_get_result($stmt);
?>
<form class="row g-2 mb-3"><div class="col-md-4"><label class="form-label">From</label><input class="form-control" type="date" name="from" value="<?=e($from)?>"></div><div class="col-md-4"><label class="form-label">To</label><input class="form-control" type="date" name="to" value="<?=e($to)?>"></div><div class="col-md-4 d-flex align-items-end"><button class="btn btn-primary">Filter</button></div></form>
<div class="table-responsive"><table class="table table-striped"><tr><th>Invoice</th><th>Date</th><th>Admin</th><th>Total</th><th>Payment</th><th>View</th></tr><?php while($s=mysqli_fetch_assoc($rows)): ?><tr><td><?=e($s["invoice_no"])?></td><td><?=e($s["sale_date"])?></td><td><?=e($s["full_name"])?></td><td>৳<?=number_format($s["total"]-$s["discount"],2)?></td><td><?=e($s["payment_method"])?></td><td><a class="btn btn-sm btn-outline-primary" href="invoice.php?id=<?=$s["id"]?>">Invoice</a></td></tr><?php endwhile; ?></table></div>
<?php page_footer(); ?>
