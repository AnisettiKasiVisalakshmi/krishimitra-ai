async function getCropRecommendation(){

const district =
document.getElementById("district").value;

const soil =
document.getElementById("soil").value;

const water =
document.getElementById("water").value;

document.getElementById("cropResult").innerHTML =
"Loading...";

const response = await fetch(
"/crop-recommendation",
{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
district:district,
soil_type:soil,
water_availability:water
})
}
);

const data = await response.json();

document.getElementById("cropResult").innerText =
data.recommendation;
}


async function getWeatherAlert(){

document.getElementById("weatherResult").innerHTML =
"Loading...";

const response =
await fetch("/weather-alert");

const data =
await response.json();

document.getElementById("weatherResult").innerText =
data.alert;
}


async function detectDisease(){

const file =
document.getElementById("imageFile").files[0];

if(!file){
alert("Select image");
return;
}

const formData =
new FormData();

formData.append(
"file",
file
);

document.getElementById("diseaseResult").innerHTML =
"Analyzing...";

const response =
await fetch(
"/disease-detection",
{
method:"POST",
body:formData
}
);

const data =
await response.json();

document.getElementById("diseaseResult").innerText =
data.diagnosis;
}


async function askAI(){

const question =
document.getElementById("question").value;

document.getElementById("chatResult").innerHTML =
"Thinking...";

const response =
await fetch(
"/chat",
{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
question:question
})
}
);

const data =
await response.json();

document.getElementById("chatResult").innerText =
data.answer;
}