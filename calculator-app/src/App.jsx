import { useState } from "react";
import "./App.css";

function App() {
  const [display, setDisplay] = useState("");

  const handleClick = (value) => {
    if (value === "AC") {
      setDisplay("");
    } else if (value === "=") {
      calculate();
    } else {
      setDisplay((prev) => prev + value);
    }
  };

  const calculate = async () => {
    try {
      // prevent invalid input
      if (!display || /[+\-*/^]$/.test(display)) {
        setDisplay("Error");
        return;
      }

      const response = await fetch("http://127.0.0.1:8000/calculate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          expression: display,
        }),
      });

      const data = await response.json();

      if (data.result !== undefined) {
        setDisplay(data.result.toString());
      } else {
        setDisplay("Error");
      }

    } catch (err) {
      setDisplay("Error");
    }
  };

  const buttons = [
    ["AC", "(", ")", "^"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
  ];

  return (
    <div className="calculator">
      <div className="display">{display || "0"}</div>

      {buttons.map((row, i) => (
        <div key={i} className="row">
          {row.map((btn) => (
            <button
              key={btn}
              className={
                btn === "="
                  ? "equal"
                  : ["+", "-", "*", "/", "^"].includes(btn)
                  ? "operator"
                  : ""
              }
              onClick={() => handleClick(btn)}
            >
              {btn}
            </button>
          ))}
        </div>
      ))}
    </div>
  );
}

export default App; 