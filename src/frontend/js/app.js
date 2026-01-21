async function askChatbot() {
  let q = document.getElementById("question").value;
  let res = await fetch("/chatbot/", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({question: q})
  });
  let data = await res.json();
  document.getElementById("chatResult").innerText = data.answer;
}

document.getElementById("eligibilityForm")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  let age = document.getElementById("age").value;
  let income = document.getElementById("income").value;
  let family = document.getElementById("family").checked;
  let res = await fetch("/eligibility/", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({age: parseInt(age), income: parseInt(income), has_family: family})
  });
  let data = await res.json();
  document.getElementById("result").innerText = "Eligible Schemes: " + data.eligible_schemes.join(", ");
});
