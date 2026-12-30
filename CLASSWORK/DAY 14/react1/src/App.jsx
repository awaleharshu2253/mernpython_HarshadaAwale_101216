
import React, { useState } from 'react';

function App() {
  const [count, setCount] = useState(5);

  return (
    <div style={
      { textAlign: 'center', marginTop: '100px'}}>
      <h1>My 1st React App </h1>

      <h2>Count: {count}</h2>

      <button onClick={() => setCount(count + 1)}>
        Increment
      </button>

      <button onClick={() => setCount(count - 1)}>
        Decrement
      </button>

      <button onClick={() => setCount(10)}>
        Reset
      </button>

       <button onClick={() => setCount(count + 5)}>
        INC BY 5
      </button>
    </div>
  );
}

export default App;
