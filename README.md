# Sri Lankan NIC Validator using Deterministic Finite Automaton (DFA)

[![Academic Project](https://img.shields.io/badge/Academic-Project-blue)](https://github.com)
[![Automata Theory](https://img.shields.io/badge/Automata-Theory-green)](https://github.com)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow)](https://python.org)
[![React](https://img.shields.io/badge/React-18.2-blue)](https://reactjs.org)

## 🎓 Project Overview

This is a complete academic project for an **Automata Theory** course that implements a **Deterministic Finite Automaton (DFA)** to validate the structural format of **Sri Lankan National Identity Card (NIC) numbers**.

The project demonstrates fundamental concepts of formal languages and automata theory while addressing a real-world problem relevant to Sri Lanka.

### 🇱🇰 National Relevance

Sri Lanka issues National Identity Cards with two distinct formats:
- **Old Format**: 9 digits followed by 'V' or 'X' (issued before 2016)
- **New Format**: 12 digits (issued from 2016 onwards)

This validator uses finite automata theory to recognize and accept only structurally valid NIC numbers.

---

## 📚 Automata Theory Concepts

### DFA Definition

A **Deterministic Finite Automaton (DFA)** is a 5-tuple: **M = (Q, Σ, δ, q₀, F)**

Where:
- **Q**: Finite set of states
- **Σ**: Input alphabet
- **δ**: Transition function (δ: Q × Σ → Q)
- **q₀**: Start state
- **F**: Set of accepting states

### Our DFA Specification

#### Alphabet (Σ)
```
Σ = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, V, X}
```

#### States (Q)
```
Q = {
    q0,              # Start state (0 characters)
    q1, q2, ..., q9, # States for digits 1-9
    q10, q11, q12,   # States for digits 10-12
    q13,             # Accept state (12 digits - new format)
    q_old_accept,    # Accept state (9 digits + V/X - old format)
    q_reject         # Reject state
}
```

#### Start State (q₀)
```
q₀ = q0
```

#### Accepting States (F)
```
F = {q13, q_old_accept}
```

#### Transition Function (δ)

| Current State | Input | Next State | Description |
|--------------|-------|------------|-------------|
| q0 | digit | q1 | First digit processed |
| q1-q8 | digit | q2-q9 | Processing digits 2-9 |
| q9 | digit | q10 | Continue to new format |
| q9 | V or X | q_old_accept | Accept old format |
| q10 | digit | q11 | 10th digit |
| q11 | digit | q12 | 11th digit |
| q12 | digit | q13 | Accept new format |
| Any state | invalid | q_reject | Invalid input |

### State Transition Diagram

```
      digit        digit        digit              digit
(q0) ------→ (q1) ------→ ... ------→ (q9) -----→ (q10)
                                        |           |
                                        | V or X    | digit
                                        ↓           ↓
                                  [q_old_accept]  (q11)
                                                    |
                                                    | digit
                                                    ↓
                                                  (q12)
                                                    |
                                                    | digit
                                                    ↓
                                                  [q13]

Legend:
  (qX)  - Regular state
  [qX]  - Accepting state
  ----→ - Transition
```

---

## ✅ Accepted NIC Formats

### 1. Old Format (Pre-2016)
- **Structure**: 9 digits + V or X
- **Examples**:
  - `981234567V` ✓
  - `981234567X` ✓
  - `850123456V` ✓

### 2. New Format (2016 onwards)
- **Structure**: 12 digits
- **Examples**:
  - `199812345678` ✓
  - `200012345678` ✓
  - `202301234567` ✓

### ❌ Rejected Formats
- `98123456V` (only 8 digits)
- `1234567890V` (10 digits + V)
- `981234567` (9 digits without suffix)
- `1998123456789` (13 digits)
- `981234567A` (invalid suffix)
- `abc123456V` (contains letters)

---

## 🚀 Project Structure

```
nic-dfa-validator/
├── backend/
│   ├── dfa.py              # DFA implementation
│   ├── app.py              # Flask API
│   ├── test_cases.py       # Comprehensive tests
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         # Styling
│   │   ├── index.js        # React entry point
│   │   └── index.css       # Global styles
│   └── package.json        # Node dependencies
└── README.md               # This file
```

---

## 🛠️ Installation & Setup

### Prerequisites
- **Python 3.8+**
- **Node.js 14+** and npm
- **pip** (Python package manager)

### Backend Setup

1. **Navigate to backend directory**:
   ```powershell
   cd backend
   ```

2. **Create virtual environment (recommended)**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run the Flask API**:
   ```powershell
   python app.py
   ```
   
   The API will start on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```powershell
   cd frontend
   ```

2. **Install dependencies**:
   ```powershell
   npm install
   ```

3. **Start React development server**:
   ```powershell
   npm start
   ```
   
   The frontend will open at `http://localhost:3000`

---

## 🧪 Testing

### 1. Run DFA Unit Tests

Test the DFA logic directly:
```powershell
cd backend
python dfa.py
```

### 2. Run Comprehensive Test Suite

Execute all test cases:
```powershell
cd backend
python test_cases.py
```

This will run **100+ test cases** covering:
- Valid old format NICs
- Valid new format NICs
- Invalid length inputs
- Invalid character inputs
- Edge cases and boundary conditions

### 3. CLI Interactive Testing

Test the validator interactively:
```powershell
cd backend
python app.py cli
```

Enter NIC numbers and see validation results in real-time.

### 4. API Testing

Test the REST API using curl or Postman:

```powershell
# Using PowerShell
Invoke-RestMethod -Uri "http://localhost:5000/validate-nic" -Method POST -ContentType "application/json" -Body '{"nic":"981234567V"}'
```

---

## 📖 Usage Examples

### Backend (Python)

#### Using the DFA directly:
```python
from dfa import NIC_DFA

# Create DFA instance
dfa = NIC_DFA()

# Validate old format
result, details = dfa.validate("981234567V")
print(result)  # Output: ACCEPT

# Validate new format
result, details = dfa.validate("199812345678")
print(result)  # Output: ACCEPT

# Invalid input
result, details = dfa.validate("12345678")
print(result)  # Output: REJECT
print(details['reason'])  # Output: Incomplete input...
```

#### Using the API:
```python
import requests

response = requests.post(
    'http://localhost:5000/validate-nic',
    json={'nic': '981234567V'}
)

data = response.json()
print(data['result'])  # Output: ACCEPT
```

### Frontend (React)

Simply open `http://localhost:3000` and:
1. Enter a NIC number in the input field
2. Click "Validate NIC"
3. View the result (ACCEPT/REJECT) with details

---

## 🔍 Sample Test Cases

| Input | Expected | Format |
|-------|----------|--------|
| `981234567V` | ✅ ACCEPT | Old (9 digits + V) |
| `981234567X` | ✅ ACCEPT | Old (9 digits + X) |
| `199812345678` | ✅ ACCEPT | New (12 digits) |
| `200012345678` | ✅ ACCEPT | New (12 digits) |
| `98123456V` | ❌ REJECT | Only 8 digits |
| `981234567` | ❌ REJECT | No suffix |
| `1998123456789` | ❌ REJECT | 13 digits |
| `981234567A` | ❌ REJECT | Invalid suffix |

---

## ⚠️ Important Limitations

### What This Project DOES:
✅ Validates **structural format** of NIC numbers  
✅ Checks correct number of digits  
✅ Verifies correct suffix (V or X) for old format  
✅ Ensures input contains only valid characters  

### What This Project DOES NOT:
❌ **Age validation** - Does not check if the person is old enough  
❌ **Year validation** - Does not compare year with current year  
❌ **Database verification** - Does not check if NIC exists in government records  
❌ **Birth date extraction** - Does not parse or validate embedded dates  
❌ **Gender validation** - Does not validate gender digit in new format  

### Why These Limitations?

This is an **Automata Theory** project focusing on **formal languages and DFA**. The DFA model is suitable for **pattern recognition** but cannot perform:
- Arithmetic operations (age calculation)
- Comparisons (year vs current year)
- External lookups (database checks)

These limitations are **intentional** and demonstrate the appropriate scope of finite automata in computer science education.

---

## 🎯 Educational Value

This project demonstrates:

1. **Formal Language Theory**
   - Alphabet definition
   - State machine design
   - Transition functions

2. **Automata Implementation**
   - Converting theoretical DFA to working code
   - Character-by-character processing
   - State management

3. **Real-World Application**
   - Solving actual identification validation problem
   - Understanding format specifications
   - Handling multiple valid patterns

4. **Software Engineering**
   - API design (REST)
   - Frontend-backend integration
   - Testing strategies
   - Code documentation

---

## 🏗️ Architecture

```
┌─────────────────┐
│  React Frontend │
│  (Port 3000)    │
└────────┬────────┘
         │ HTTP POST
         │ /validate-nic
         ↓
┌─────────────────┐
│  Flask API      │
│  (Port 5000)    │
└────────┬────────┘
         │ Function Call
         ↓
┌─────────────────┐
│  DFA Engine     │
│  (dfa.py)       │
└─────────────────┘
```

---

## 🤝 Contributing

This is an academic project. For educational purposes:
- Feel free to study and learn from the code
- Extend the DFA for other validation patterns
- Improve test coverage
- Enhance the UI/UX

---

## 📝 License

This is an academic project for educational purposes.

---

## 👥 Authors

**Automata Theory Assignment**  
Academic Project - 2024

---

## 📚 References

1. Hopcroft, J. E., & Ullman, J. D. (1979). *Introduction to Automata Theory, Languages, and Computation*
2. Sipser, M. (2012). *Introduction to the Theory of Computation*
3. Sri Lankan Department of Registration of Persons - NIC Format Specifications

---

## 🐛 Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check if port 5000 is available
- Verify all dependencies are installed: `pip list`

### Frontend won't start
- Ensure Node.js is installed
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and run `npm install` again

### CORS errors
- Ensure backend is running on port 5000
- Check that Flask-CORS is installed
- Verify frontend is making requests to correct URL

### Tests failing
- Run DFA tests first: `python dfa.py`
- Check Python version compatibility
- Verify no import errors

---

## 📞 Support

For academic questions or issues:
1. Review the DFA state diagram above
2. Check the comprehensive test cases
3. Read the code comments in `dfa.py`
4. Test using CLI mode for debugging

---

## ⭐ Acknowledgments

Special thanks to:
- Automata Theory course instructors
- Sri Lankan Department of Registration for NIC format specifications
- Open source community for Flask and React

---

**Happy Learning! 🎓**

*This project demonstrates the practical application of theoretical computer science concepts in solving real-world problems.*