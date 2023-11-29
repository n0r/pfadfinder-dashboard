<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, user-scalable=no">

<link rel="stylesheet" type="text/css" href="css/main.css">

<title>Smarthome</title>
</head>

<body style="background-color: #FFF;">
<?php      
if(isset($_POST['textdata']))
{	
	$deletestring = "-" . PHP_EOL;
	$shutdownstring = '*--*' . PHP_EOL;

	$data=$_POST['textdata'] . PHP_EOL;
	echo ($data);
	if ($data == $deletestring) {
		echo ('if1 <br>');
		// load the data and delete the line from the array 
		$lines = file('data.txt'); 
		$last = sizeof($lines) - 1 ; 
		unset($lines[$last]); 

		// write the new data to the file 
		$fp = fopen('data.txt', 'w'); 
		fwrite($fp, implode('', $lines)); 
		fclose($fp); 
		echo($last . '<br>');
		}

	elseif ($data == $shutdownstring) {
		echo ('if222');
		shell_exec("sudo python /var/www/html/python/shutdown.py");
		}
	
	else {
	echo ('if3');
	$fp = fopen('data.txt', 'a');
	fwrite($fp, $data);
	fclose($fp);	
	}
	
}
?>

<header>
<article>Pfadinders Flammkuchen</article>
<table><tr><th>Abholbereit</th><th></th></tr></table>
</header>

<?php 
		$file = "data.txt";
		$numbers = file($file);
		$line0 = $numbers[count($numbers)-1];
		$line1 = $numbers[count($numbers)-2];
		$line2 = $numbers[count($numbers)-3];
		$line3 = $numbers[count($numbers)-4];
		$line4 = $numbers[count($numbers)-5];

		echo ('<div class="smallnumbs"><h2>' . $line4 . '<br></h2>' .
			  '<h2>' . $line3 . '<br></h2>' .
			  '<h2>' . $line2 . '<br></h2>' .
			  '<h2>' . $line1 . '<br></h2></div>' .
			  '<div><h1>' . $line0 . '</h1></div>'
			);
?>

<form autocomplete="off" method="post">
<input autofocus type="text" name="textdata"><br>
</form>


</body>
</html>