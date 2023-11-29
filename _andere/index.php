<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, user-scalable=no">
<link href='https://fonts.googleapis.com/css?family=Oswald&display=swap' rel='stylesheet' type='text/css'>

<link rel="stylesheet" type="text/css" href="css/main.css">

<title>Smarthome</title>
</head>

<body>
<?php
if (isset($_GET["id"])){
$id = $_GET["id"];

/*if ($id == "l1")
{
shell_exec("python python/l1.py");
echo "l11111111111111";
}*/

if ($id !== "0")
{
$shell = "python python/" . $id . ".py";
shell_exec($shell);
}
}
?>
<header>
<!--<div class="logo"></div>-->
<article>CAFE E61</article>
</header>

<article class="content">
	<article>Szenen</article>
	<ul>
		<li class="rot"><a href="?id=theverbundl">CAFE</a></li>
		<li class="rot"><a href="?id=theverbundlb">CAFE BRIGHT Bright</a></li>
		<li class="rot"><a href="?id=workshops">Workshop L00P</a></li>
		<li class="rot"><a href="?id=workshopsb">Workshop L00P Bright</a></li>
		<li class="rot"><a href="?id=alarm">Alarm</a></li>
	</ul>
</article>

<article class="content">
	<article>Farben</article>
	<ul>
		<li class="rot"><a href="?id=off">Off</a></li>
		<li class="rot"><a href="?id=white">Weiss</a></li>
		<li class="rot"><a href="?id=red">Red</a></li>
		<li class="rot"><a href="?id=gelb">Gelb</a></li>
		<li class="rot"><a href="?id=gruen">Grün</a></li>
		<li class="rot"><a href="?id=lila">Lila</a></li>
		<li class="rot"><a href="?id=blau">Blau</a></li>
	</ul>
</article>

</body>
</html>