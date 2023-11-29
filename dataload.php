				<!-- For Coding, when js disabled-->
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