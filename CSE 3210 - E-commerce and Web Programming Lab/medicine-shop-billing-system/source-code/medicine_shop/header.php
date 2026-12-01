<?php
$name = $_SESSION["admin_name"] ?? "Admin";
?>
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title><?=e($page_title)?> - Medicine Shop</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/select2@4.1.0-rc.0/dist/css/select2.min.css" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/select2@4.1.0-rc.0/dist/js/select2.min.js"></script>
</head>
<body>
<nav class="navbar navbar-dark bg-primary px-3">
  <a class="navbar-brand" href="index.php">Medicine Shop Billing</a>
  <span class="text-white">Welcome, <?=e($name)?> | <a class="text-white" href="logout.php">Logout</a></span>
</nav>
<div class="container-fluid">
<div class="row">
