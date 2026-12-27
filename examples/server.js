import express from 'express';

const app = express();

app.get('/hello', (req, res) => {
  res.send('Привет с сервера!');
});

// Без этой строки сервер не запустится!
app.listen(3000, () => {
  console.log('Сервер работает: http://localhost:3000/hello');
});
