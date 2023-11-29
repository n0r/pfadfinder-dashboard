<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, user-scalable=no">

<link rel="stylesheet" type="text/css" href="css/main.css">

<script src="js/jquery-latest.js"></script>

<script type="text/javascript">
//    setInterval("my_function();",5000); 
//    function my_function(){
//      $('#refresh').load("dataload.php" + ' #time');
//    }
	console.log;
	var auto_refresh = setInterval(
	function () {
	    $('#refresh').load('dataload.php');/*.fadeIn(1000)*/
	}, 1000); // refresh every 10000 milliseconds
</script>

<!--<script>
	console.log()
$(document).ready(function(){
    $("#div1").fadeIn();
    $("#div2").fadeIn("slow");
    $("#slowfade").fadeIn(3000);
});
</script>-->

<title>Anzeigetafel</title>
</head>

<body>

	<section id="left">
		<header>
			<p>Pfadfinders<br>Flammkuchen</p>
		</header>


		<div class="text">Abholbereit:</div>
		<div id="slowfade"></div>
			<content id="refresh">

			</content>
	</section>

	<section id="right">
		<div class="logo m80"></div>

		<article class="m80" style="margin-top: 4.1vw !important;">
			<h2>Infos?</h2>
			<div class="text web"><span>dpsg-cherusker.de</span></div>
			<div class="text instagram"><span>dpsg_cherukser_frankfurt</span></div>
			<div class="text facebook"><span>facebook.com/dpsgcherusker</span></div>
		</article>
	</section>
		
</body>
</html>