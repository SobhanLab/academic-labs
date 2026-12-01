<?php
require "connect.php"; require_login(); page_header("Profit / Loss Report");
$from=$_GET["from"] ?? date("Y-m-01"); $to=$_GET["to"] ?? date("Y-m-d");
$stmt=mysqli_prepare($conn,"SELECT COUNT(*) AS bills, COALESCE(SUM(total),0) AS subtotal, COALESCE(SUM(discount),0) AS discount, COALESCE(SUM(total_cost),0) AS cost FROM sales WHERE DATE(sale_date) BETWEEN ? AND ?");
mysqli_stmt_bind_param($stmt,"ss",$from,$to); mysqli_stmt_execute($stmt); $r=mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));
$revenue=$r["subtotal"]-$r["discount"]; $profit=$revenue-$r["cost"];
?>
<form class="row g-2 mb-4"><div class="col-md-4"><label class="form-label">From</label><input class="form-control" type="date" name="from" value="<?=e($from)?>"></div><div class="col-md-4"><label class="form-label">To</label><input class="form-control" type="date" name="to" value="<?=e($to)?>"></div><div class="col-md-4 d-flex align-items-end"><button class="btn btn-primary">Generate Report</button></div></form>
<div class="row g-3"><div class="col-md-3"><div class="stat-card"><span>Total Bills</span><h3><?=e($r["bills"])?></h3></div></div><div class="col-md-3"><div class="stat-card"><span>Gross Sales</span><h3>৳<?=number_format($r["subtotal"],2)?></h3></div></div><div class="col-md-3"><div class="stat-card"><span>Discount</span><h3>৳<?=number_format($r["discount"],2)?></h3></div></div><div class="col-md-3"><div class="stat-card"><span>Cost of Goods</span><h3>৳<?=number_format($r["cost"],2)?></h3></div></div></div>
<div class="card p-4 mt-4"><p>Net Revenue: <b>৳<?=number_format($revenue,2)?></b></p><h4>Profit / Loss: <span class="<?=$profit>=0?'text-success':'text-danger'?>">৳<?=number_format($profit,2)?></span></h4><small class="text-muted">Profit = (Gross Sales − Discount) − Cost of Goods Sold. Cost is preserved at the time of sale.</small></div>
<?php page_footer(); ?>
