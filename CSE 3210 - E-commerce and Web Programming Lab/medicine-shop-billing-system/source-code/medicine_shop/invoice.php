<?php
require "connect.php"; require_login();
$id=(int)($_GET["id"] ?? 0);
$stmt=mysqli_prepare($conn,"SELECT s.*,a.full_name FROM sales s JOIN admins a ON a.id=s.admin_id WHERE s.id=?");
mysqli_stmt_bind_param($stmt,"i",$id); mysqli_stmt_execute($stmt); $sale=mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));
if(!$sale) die("Invoice not found.");
$stmt=mysqli_prepare($conn,"SELECT * FROM sale_items WHERE sale_id=?"); mysqli_stmt_bind_param($stmt,"i",$id); mysqli_stmt_execute($stmt); $items=mysqli_stmt_get_result($stmt);
page_header("Invoice");
?>
<div class="invoice-box"><div class="d-flex justify-content-between"><div><h3>MEDICINE SHOP</h3><p>Sales Invoice</p></div><div class="text-end"><b><?=e($sale["invoice_no"])?></b><br><?=e($sale["sale_date"])?></div></div><hr><p>Served by: <?=e($sale["full_name"])?></p><table class="table"><tr><th>Medicine</th><th>Qty</th><th>Unit Price</th><th>Amount</th></tr><?php while($it=mysqli_fetch_assoc($items)): ?><tr><td><?=e($it["medicine_name"])?></td><td><?=e($it["quantity"])?></td><td>৳<?=number_format($it["selling_price"],2)?></td><td>৳<?=number_format($it["line_total"],2)?></td></tr><?php endwhile; ?></table><div class="text-end"><p>Subtotal: ৳<?=number_format($sale["subtotal"],2)?></p><p>Discount: ৳<?=number_format($sale["discount"],2)?></p><h4>Total: ৳<?=number_format($sale["total"]-$sale["discount"],2)?></h4><p>Payment: <?=e($sale["payment_method"])?></p></div><p class="text-center mt-4">Thank you. Get well soon!</p></div><button class="btn btn-primary no-print" onclick="window.print()">Print Invoice</button> <a class="btn btn-secondary no-print" href="billing.php">New Bill</a>
<?php page_footer(); ?>
