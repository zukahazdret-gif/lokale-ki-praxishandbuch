const antwort = await fetch(
  'http://127.0.0.1:11434/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      model: 'qwen3.5:4b',
      stream: false,
      think: false,
      messages: [{ role: 'user',
        content: 'Ein kurzer Werbespruch für eine '
          + 'Bäckerei in Bern.' }],
    }),
  });
const daten = await antwort.json();
console.log(daten.message.content);
