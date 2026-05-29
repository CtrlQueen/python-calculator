# 🧮 Python Calculator

A clean, beginner-friendly **command-line calculator** built with Python.  
Supports six arithmetic operations with full input validation and error handling.

---

## ✨ Features

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division (with divide-by-zero protection)
- 📐 Modulus (remainder)
- 💥 Power / Exponentiation
- 🛡️ Input validation — handles non-numeric input gracefully
- 🔁 Continuous loop — perform multiple calculations in one session

---

## 🚀 Getting Started

### Prerequisites
- Python **3.6+** installed on your machine  
  → [Download Python](https://www.python.org/downloads/)

### Run the Calculator

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/python-calculator.git

# Navigate into the project folder
cd python-calculator

# Run the calculator
python calculator.py
```

---

## 🖥️ Demo

```
========================================
        🧮  Python Calculator
========================================

Select an operation:
  1. Addition         (+)
  2. Subtraction      (-)
  3. Multiplication   (*)
  4. Division         (/)
  5. Modulus          (%)
  6. Power            (**)
  7. Exit
----------------------------------------
  Your choice: 1

  [Addition]
  Enter first number  : 15
  Enter second number : 7

  ✅  15.0 + 7.0 = 22
```

---

## 📁 Project Structure

```
python-calculator/
│
├── calculator.py   # Main application file
└── README.md       # Project documentation
```

---

## 🛠️ How It Works

| File | Purpose |
|------|---------|
| `calculator.py` | All logic — operations, input handling, and the main loop |

Each operation is a **pure function** (`add`, `subtract`, `multiply`, etc.), making the code easy to test and extend.

---

## 🔧 Possible Improvements

- [ ] Add a calculation history log
- [ ] Support for scientific functions (square root, sin, cos)
- [ ] Build a GUI version using `tkinter`
- [ ] Write unit tests with `pytest`

---

## 🤝 Contributing

Pull requests are welcome!  
1. Fork the repo  
2. Create a new branch: `git checkout -b feature/your-feature`  
3. Commit your changes: `git commit -m "Add your feature"`  
4. Push to the branch: `git push origin feature/your-feature`  
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Your Name**  
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)  
- LinkedIn: [your-linkedin](https://linkedin.com/in/your-linkedin)

---

⭐ **If you found this project helpful, please give it a star!** ⭐
