<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sarthak Scanner</title>

<style>
body {
  background: #101827;
  color: white;
  font-family: Arial;
  padding: 20px;
}
h1 {
  color: #00e676;
  text-align: center;
}
.box {
  background: #1e293b;
  padding: 20px;
  border-radius: 12px;
  margin-top: 20px;
}
button {
  background: #00c853;
  color: black;
  padding: 14px;
  width: 100%;
  border: none;
  border-radius: 8px;
  font-size: 18px;
}
li {
  margin: 15px;
}
</style>
</head>

<body>

<h1>SARTHAK SCANNER</h1>

<div class="box">
<h2>Stock Selection Rules</h2>

<ul>
<li>Monthly Supertrend (10,3) Green</li>
<li>Weekly Supertrend (10,3) Green</li>
<li>Daily Supertrend (10,3) Green</li>
<li>Daily Close > EMA 50</li>
<li>Daily Volume > SMA 20</li>
</ul>

<button onclick="alert('Scanner interface ready! Live market data connection is not yet configured.')">
SCAN NOW
</button>

</div>

</body>
</html>
