const key = process.env.APICLO_API_KEY;
if (!key) {
  console.error("Set APICLO_API_KEY first");
  process.exit(1);
}

const response = await fetch("https://apiclo.com/v1/chat/completions", {
  method: "POST",
  headers: {
    Authorization: `Bearer ${key}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model: "deepseek-v4.1-flash-1214",
    messages: [{ role: "user", content: "Say hello in one sentence." }],
  }),
  signal: AbortSignal.timeout(60000),
});

if (!response.ok) {
  console.error(`HTTP ${response.status}`);
  process.exit(1);
}

const data = await response.json();
console.log(data.choices[0].message.content);
