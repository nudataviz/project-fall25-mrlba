# Observable Framework React Example

Two side-by-side panels demonstrating React components in Observable Framework.
```js
import * as React from "npm:react";
import * as ReactDOM from "npm:react-dom/client";

const {useState} = React;

function LeftPanel() {
  const [count, setCount] = useState(0);
  
  return React.createElement("div", {
    className: "panel"
  },
    React.createElement("h2", {
      className: "panel-title"
    }, "Left Panel"),
    React.createElement("p", {
      className: "panel-text"
    }, "Click count: ", count),
    React.createElement("button", {
      onClick: () => setCount(count + 1),
      className: "panel-button"
    }, "Increment")
  );
}

function RightPanel() {
  const [text, setText] = useState("");
  
  return React.createElement("div", {
    className: "panel"
  },
    React.createElement("h2", {
      className: "panel-title"
    }, "Right Panel"),
    React.createElement("input", {
      type: "text",
      value: text,
      onChange: (e) => setText(e.target.value),
      placeholder: "Type something...",
      className: "panel-input"
    }),
    React.createElement("p", {
      className: "panel-text"
    }, "You typed: ", 
      React.createElement("strong", {
        className: "panel-strong"
      }, text || "(nothing yet)")
    )
  );
}

function BottomPanel() {
  const [items, setItems] = useState(["Item 1", "Item 2", "Item 3"]);
  const [newItem, setNewItem] = useState("");
  
  const addItem = () => {
    if (newItem.trim()) {
      setItems([...items, newItem]);
      setNewItem("");
    }
  };
  
  return React.createElement("div", {
    className: "panel"
  },
    React.createElement("h2", {
      className: "panel-title"
    }, "Bottom Panel"),
    React.createElement("div", {
      className: "panel-input-group"
    },
      React.createElement("input", {
        type: "text",
        value: newItem,
        onChange: (e) => setNewItem(e.target.value),
        onKeyPress: (e) => e.key === "Enter" && addItem(),
        placeholder: "Add a new item...",
        className: "panel-input panel-input-flex"
      }),
      React.createElement("button", {
        onClick: addItem,
        className: "panel-button"
      }, "Add")
    ),
    React.createElement("ul", {
      className: "panel-list"
    }, items.map((item, index) => 
      React.createElement("li", {
        key: index,
        className: "panel-list-item",
        style: {
          borderBottom: index < items.length - 1 ? "1px solid var(--theme-foreground-faint)" : "none"
        }
      }, item)
    ))
  );
}

const container = display(document.createElement("div"));
container.className = "panel-container";

const root = ReactDOM.createRoot(container);
root.render(
  React.createElement(React.StrictMode, null,
    React.createElement(LeftPanel),
    React.createElement(RightPanel),
    React.createElement("div", {
      className: "panel-full-width"
    }, React.createElement(BottomPanel))
  )
);
```