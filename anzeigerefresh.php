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

		<article id="sidecar-infos" class="m80 sidecar">
			<h2>Infos?</h2>
			<div class="text web"><span>dpsg-cherusker.de</span></div>
			<div class="text instagram"><span>dpsg_cherukser_frankfurt</span></div>
			<div class="text whatsapp"><span>+49 172 75 35 007</span></div>
		</article>
		<article id="sidecar-image" class="m80 sidecar" style="display: none;">
			<img src="/img/leitersuche.jpg" width="58%" />
		</article>
	</section>

	<script>
		// document.getElementsById("sidecar-infos").style.display = "block";
		let toggle = 'a';
		let toggle_sidecar = setInterval(
			function() {
				if (toggle == 'a') {
					document.getElementById("sidecar-infos").style.display = "none";
					document.getElementById("sidecar-image").style.display = "block";
					console.log(toggle);
				} else if (toggle == 'b') {
					document.getElementById("sidecar-infos").style.display = "block";
					document.getElementById("sidecar-image").style.display = "none";
					console.log(toggle);
				}
			}, 10000);
	</script>
</body>

</html>