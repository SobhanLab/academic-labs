<?php
require "connect.php"; require_login();
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    check_csrf();
    $ids=$_POST["medicine_id"] ?? []; $qtys=$_POST["qty"] ?? [];
    $discount=max(0,(float)($_POST["discount"] ?? 0)); $payment=$_POST["payment_method"] ?? "Cash";
    if (!is_array($ids) || count($ids)===0) { set_message("Add at least one medicine.", "danger"); header("Location: billing.php"); exit; }
    mysqli_begin_transaction($conn);
    try {
        $items=[]; $subtotal=0; $totalCost=0;
        foreach($ids as $i=>$rawId) {
            $mid=(int)$rawId; $qty=filter_var($qtys[$i] ?? null,FILTER_VALIDATE_INT);
            if($mid<=0 || $qty===false || $qty<1) throw new Exception("Quantity must be a positive whole number.");
            $stmt=mysqli_prepare($conn,"SELECT * FROM medicines WHERE id=? FOR UPDATE");
            mysqli_stmt_bind_param($stmt,"i",$mid); mysqli_stmt_execute($stmt);
            $m=mysqli_fetch_assoc(mysqli_stmt_get_result($stmt));
            if(!$m) throw new Exception("Medicine not found.");
            if($m["expiry_date"] < date("Y-m-d")) throw new Exception($m["name"]." is expired and cannot be sold.");
            if($m["stock"] < $qty) throw new Exception("Insufficient stock for ".$m["name"].".");
            $line=$m["selling_price"]*$qty; $cost=$m["cost_price"]*$qty;
            $subtotal += $line; $totalCost += $cost;
            $items[]=["medicine_id"=>$mid,"name"=>$m["name"],"qty"=>$qty,"price"=>$m["selling_price"],"cost"=>$m["cost_price"],"line"=>$line];
        }
        if($discount>$subtotal) throw new Exception("Discount cannot exceed subtotal.");
        $total=$subtotal; $invoice="INV-".date("Ymd")."-".strtoupper(bin2hex(random_bytes(3)));
        $admin=(int)$_SESSION["admin_id"];
        $stmt=mysqli_prepare($conn,"INSERT INTO sales(invoice_no,admin_id,subtotal,discount,total,total_cost,payment_method) VALUES(?,?,?,?,?,?,?)");
        mysqli_stmt_bind_param($stmt,"sidddds",$invoice,$admin,$subtotal,$discount,$total,$totalCost,$payment);
        mysqli_stmt_execute($stmt); $saleId=mysqli_insert_id($conn);
        foreach($items as $it) {
            $stmt=mysqli_prepare($conn,"INSERT INTO sale_items(sale_id,medicine_id,medicine_name,quantity,selling_price,cost_price,line_total) VALUES(?,?,?,?,?,?,?)");
            mysqli_stmt_bind_param($stmt,"iisiddd",$saleId,$it["medicine_id"],$it["name"],$it["qty"],$it["price"],$it["cost"],$it["line"]);
            mysqli_stmt_execute($stmt);
            $stmt=mysqli_prepare($conn,"UPDATE medicines SET stock=stock-? WHERE id=?");
            mysqli_stmt_bind_param($stmt,"ii",$it["qty"],$it["medicine_id"]); mysqli_stmt_execute($stmt);
        }
        mysqli_commit($conn);
        header("Location: invoice.php?id=".$saleId); exit;
    } catch(Exception $ex) {
        mysqli_rollback($conn); set_message($ex->getMessage(),"danger"); header("Location: billing.php"); exit;
    }
}
page_header("Point of Sale Billing");
$products=mysqli_query($conn,"SELECT id,name,generic_name,selling_price,mrp,stock,expiry_date FROM medicines WHERE stock>0 ORDER BY name");
$list=[]; while($p=mysqli_fetch_assoc($products)) $list[]=$p;
?>
<div class="card p-3"><div class="alert alert-info">Expired medicines are shown for stock checking. If an expired medicine is added to the cart, the system will block the entire bill.</div><div class="row g-2 align-items-end"><div class="col-md-9"><label class="form-label">Search & Select Medicine</label><select id="product" class="form-select" style="width:100%"><option value="">Type or select a medicine...</option><?php foreach($list as $p): $isExpired=($p["expiry_date"] < date("Y-m-d")); ?><option value="<?=$p["id"]?>" data-name="<?=e($p["name"])?>" data-price="<?=$p["selling_price"]?>" data-stock="<?=$p["stock"]?>" data-mrp="<?=$p["mrp"]?>" data-expired="<?=$isExpired?1:0?>"><?=e($p["name"])?> — Stock: <?=$p["stock"]?> — ৳<?=$p["selling_price"]?> <?=$isExpired?"[EXPIRED]":""?></option><?php endforeach; ?></select></div><div class="col-md-3"><button type="button" id="add" class="btn btn-primary w-100">Add to Cart</button></div></div>
<form method="post" id="billForm"><?php csrf_field(); ?><div class="table-responsive mt-4"><table class="table" id="cart"><thead><tr><th>Medicine</th><th>Price</th><th>Qty</th><th>Stock</th><th>Amount</th><th></th></tr></thead><tbody></tbody></table></div>
<div class="row justify-content-end"><div class="col-md-4"><label class="form-label">Discount (৳)</label><input class="form-control" type="number" min="0" step="0.01" name="discount" id="discount" value="0"><p class="mt-2">Subtotal: ৳<b id="subtotal">0.00</b></p><h5>Total: ৳<span id="total">0.00</span></h5><label class="form-label">Payment Method</label><select class="form-select mb-3" name="payment_method"><option>Cash</option><option>Card</option><option>Mobile Banking</option></select><button class="btn btn-success w-100" type="submit">Complete Sale & Print Invoice</button></div></div></form></div>
<script>
$(function(){
 function calc(){let sub=0;$("#cart tbody tr").each(function(){let p=Number($(this).find(".price").val()),q=Number($(this).find(".qty").val());let a=p*q;$(this).find(".amount").text(a.toFixed(2));sub+=a;});let d=Math.max(0,Number($("#discount").val())||0);$("#subtotal").text(sub.toFixed(2));$("#total").text(Math.max(0,sub-d).toFixed(2));}
 $("#product").select2({placeholder:"Type medicine name to search...",allowClear:true,width:"100%"});
 $("#add").on("click",function(){let o=$("#product option:selected");if(!o.val())return;if($("#cart tr[data-id='"+o.val()+"']").length){alert("Medicine already added.");return;}let id=o.val(),name=o.data("name"),price=Number(o.data("price")),stock=Number(o.data("stock")),expired=Number(o.data("expired"))===1;let safeName=$("<div>").text(name).html();let row=`<tr data-id="${id}" data-expired="${expired?1:0}" class="${expired?'table-danger':''}"><td>${safeName}${expired?' <strong class="text-danger">EXPIRED — cannot be sold</strong>':''}<input type="hidden" name="medicine_id[]" value="${id}"></td><td>৳${price.toFixed(2)}<input type="hidden" class="price" value="${price}"></td><td><input class="form-control qty" style="width:85px" type="number" min="1" max="${stock}" step="1" name="qty[]" value="1" required></td><td>${stock}</td><td class="amount">0.00</td><td><button type="button" class="btn btn-sm btn-danger remove">×</button></td></tr>`;$("#cart tbody").append(row);if(expired){alert("Warning: "+name+" is expired. It has been added for checking, but the entire bill will be blocked until you remove it.");}$("#product").val(null).trigger("change");calc();});
 $("#cart").on("input",".qty",calc);$("#cart").on("click",".remove",function(){$(this).closest("tr").remove();calc();});$("#discount").on("input",calc);
 $("#billForm").on("submit",function(){if(!$("#cart tbody tr").length){alert("Add at least one medicine.");return false;}let expired=$("#cart tbody tr[data-expired='1']");if(expired.length){alert("Bill blocked: remove all expired medicines from the cart before generating the invoice.");return false;}let invalid=false;$("#cart .qty").each(function(){let q=Number($(this).val()),max=Number($(this).attr("max"));if(!Number.isInteger(q)||q<1||q>max)invalid=true;});if(invalid){alert("Enter a valid whole-number quantity within available stock.");return false;}});
});
</script>
<?php page_footer(); ?>
