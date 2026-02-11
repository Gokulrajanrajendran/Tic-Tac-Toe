<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Sri Bhuvaneshwari Modern Mill - Kallakurichi</title>

<style>
body { margin:0; font-family:Arial; display:flex; }
.sidebar {
  width:250px; background:#2e7d32; color:white;
  height:100vh; padding:15px;
}
.sidebar button {
  width:100%; padding:10px; margin:6px 0;
}
.content { padding:20px; flex:1; }
.page { display:none; }
input, select { padding:8px; width:250px; margin:5px 0; }
</style>
</head>

<body>

<div class="sidebar">
  <h3>Sri Bhuvaneshwari<br>Modern Mill<br>Kallakurichi</h3>
  <button onclick="showPage('users')">Users</button>
  <button onclick="showPage('entry')">Entry</button>
  <button onclick="showPage('balance')">Balance</button>
  <button onclick="showPage('payment')">Payment</button>
</div>

<div class="content">

<div id="users" class="page">
  <h2>Users Page</h2>
  <p>Owner | Accountant | Staff</p>
</div>

<div id="entry" class="page">
  <h2>Paddy Entry</h2>
  <input id="name" placeholder="Viyabari Name"><br>
  <input id="place" placeholder="Place"><br>

  <select id="paddy">
    <option>Select Paddy Type</option>
    <option>Ponni</option>
    <option>IR20</option>
    <option>BPT</option>
  </select><br>

  <input id="kg" type="number" placeholder="Kg"><br>
  <input id="price" type="number" placeholder="Price per Kg"><br>
  <button onclick="save()">Save</button>
</div>

<div id="balance" class="page">
  <h2>Balance Check</h2>
  <input id="search" placeholder="Viyabari Name">
  <button onclick="check()">Check</button>
  <div id="result"></div>
</div>

<div id="payment" class="page">
  <h2>Payment</h2>
  <input id="payName" placeholder="Name"><br>
  <input id="payAmt" type="number" placeholder="Amount"><br>
  <button onclick="pay()">Submit</button>
</div>

</div>

<script>
let records = JSON.parse(localStorage.getItem("rice")) || [];

function showPage(id){
  document.querySelectorAll(".page").forEach(p=>p.style.display="none");
  document.getElementById(id).style.display="block";
}
showPage("users");

function save(){
  let kg = Number(kg.value);
  let price = Number(price.value);
  records.push({
    name:name.value,
    total:kg*price,
    paid:0
  });
  localStorage.setItem("rice",JSON.stringify(records));
  alert("Saved");
}

function check(){
  let r = records.filter(x=>x.name===search.value);
  result.innerHTML = r.map(x=>
    `${x.name} - Balance: ${x.total-x.paid}`
  ).join("<br>");
}

function pay(){
  records.forEach(x=>{
    if(x.name===payName.value){
      x.paid += Number(payAmt.value);
    }
  });
  localStorage.setItem("rice",JSON.stringify(records));
  alert("Payment Updated");
}
</script>

</body>
</html>
