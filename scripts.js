async function predict() {
  const input = document.getElementById("inputData").value;

  const LAMBDA_FUNCTION_URL = "https://mjvm2rg4cyydve3sx6zuejbh4e0oaswe.lambda-url.us-east-1.on.aws/"
  const response = await fetch(LAMBDA_FUNCTION_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      data: input
    })
  });

  const result = await response.json();

  if (result.prediction) {
    document.getElementById("result").innerText =
      "Prediction: " + result.prediction;
  } else {
    document.getElementById("result").innerText =
      "Error: " + result.error;
  }
}