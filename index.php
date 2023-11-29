<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, user-scalable=no">

<link rel="stylesheet" type="text/css" href="css/main.css">
<audio id="bell">
  <source src="sound/bell.mp3" type="audio/mp3">
 </audio>
<title>Flammkuchennummern</title>
</head>
<script type="text/javascript">
	function playAudio() {
		document.getElementById("bell").play();
	}
</script>

<body>
<?php      
if(isset($_POST['textdata']))
{	
	$deletestring = "-" . PHP_EOL;
	$shutdownstring = '*--*' . PHP_EOL;

	$data=$_POST['textdata'] . PHP_EOL;
	//echo ($data);
	if ($data == $deletestring) {
		//echo ('if1 <br>');
		// load the data and delete the line from the array 
		$lines = file('data.txt'); 
		$last = sizeof($lines) - 1 ; 
		unset($lines[$last]); 

		// write the new data to the file 
		$fp = fopen('data.txt', 'w'); 
		fwrite($fp, implode('', $lines)); 
		fclose($fp); 
		//echo($last . '<br>');
		}

	elseif ($data == $shutdownstring) {
		//echo ('if222');
		//shell_exec("sudo python /var/www/html/python/shutdown.py");
		shell_exec("python /var/www/html/python/shutdown.py");
		}
	
	else {
	//echo ('if3');
	$fp = fopen('data.txt', 'a');
	fwrite($fp, $data);
	fclose($fp);

	echo '<script type="text/javascript">',
     'playAudio();',
     '</script>';
	}
	
}
?>

	<section id="left">
		<header>
			<p>Pfadfinders<br>Flammkuchen</p>
		</header>


		<div class="text">Abholbereit:</div>
		<div id="slowfade"></div>
			<content id="refresh">
				<?php 
				$file = "data.txt";
				$numbers = file($file);
				$line0 = $numbers[count($numbers)-1];
				$line1 = $numbers[count($numbers)-2];
				$line2 = $numbers[count($numbers)-3];
				$line3 = $numbers[count($numbers)-4];
				$line4 = $numbers[count($numbers)-5];
				//echo ($line0 . \n . $line1 . \n . $line2);

				echo ('<div class="smallnumbs"><h2>' . $line3 
					  . '&nbsp;|&nbsp;' . $line2
					  . '&nbsp;|&nbsp;' . $line1 . '</h2></div>'
					  . '<div><h1>' . $line0 . '</h1></div>'
					);
				?>
			</content>
	</section>

	<section id="right">
		<div class="logo m80"></div>

		<article class="m80" style="margin-top: 4.1vw !important;">
			<div class="text2">Nummer, Enter (Neue Nummer)<br>-, Enter (letzte Nummer löschen)</div>
			<form autocomplete="off" method="post">
			<input autofocus type="text" name="textdata"><br>
			</form>
		</article>
	</section>


</body>
</html>
