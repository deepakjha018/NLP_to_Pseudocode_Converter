# 🧠 Natural Language → Pseudocode Converter

### 🧩 Streamlit GUI | Compiler Design Project

The **Natural Language to Pseudocode Converter** is a **rule-based compiler simulation project** built with **Python and Streamlit**.  
It converts simple **English instructions into structured pseudocode**, helping visualize how compilers interpret and transform human-like input.

This project is ideal for **Compiler Design Lab** demonstrations, as it clearly represents the **Lexical Analysis → Syntax Analysis → Code Generation** phases with an interactive GUI.

---

## 📸 Preview

*(Add your screenshots here after running the Streamlit app)*

Example Layout:
- Input Box for English instructions  
- Buttons for Convert / Clear  
- Output Sections:
  - Tokens (Lexical Output)
  - Detected Intent (Parser Output)
  - Generated Pseudocode (Code Generator Output)

---

## 🚀 Features

✅ **Modern Streamlit GUI** – Simple, clean, and fast interface  
✅ **Real-Time Conversion** – Type → Click → Get pseudocode instantly  
✅ **Rule-Based Parsing** – Detects multiple programming intents  
✅ **Educational View** – Shows compiler design phases visually  
✅ **Expandable Design** – Add new intents and pseudocode templates easily  

---

## 🧮 Example Inputs & Outputs

| **Input (English)** | **Detected Intent** | **Generated Pseudocode** |
|----------------------|---------------------|---------------------------|
| Find the largest number in the list | `find_largest` | ```START<br>SET max = list[0]<br>FOR each element in list:<br>&nbsp;&nbsp;IF element > max THEN<br>&nbsp;&nbsp;&nbsp;&nbsp;max = element<br>PRINT max<br>END``` |
| Sort the numbers in ascending order | `sort_list` | ```START<br>FOR i = 0 to length(list) - 1:<br>&nbsp;&nbsp;FOR j = i + 1 to length(list):<br>&nbsp;&nbsp;&nbsp;&nbsp;IF list[i] > list[j] THEN<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;SWAP list[i], list[j]<br>PRINT list<br>END``` |
| Count how many even numbers are in the list | `count_even` | ```START<br>SET count = 0<br>FOR each element in list:<br>&nbsp;&nbsp;IF element % 2 == 0 THEN<br>&nbsp;&nbsp;&nbsp;&nbsp;count = count + 1<br>PRINT count<br>END``` |
| Check whether a number is prime or not | `check_prime` | ```START<br>INPUT n<br>SET flag = True<br>FOR i = 2 to n/2:<br>&nbsp;&nbsp;IF n % i == 0 THEN<br>&nbsp;&nbsp;&nbsp;&nbsp;flag = False<br>&nbsp;&nbsp;&nbsp;&nbsp;BREAK<br>IF flag THEN PRINT "Prime" ELSE PRINT "Not Prime"<br>END``` |

If no intent is recognized, the app displays a friendly message:
⚠️ Sorry, I couldn’t understand the instruction. Please try rephrasing.


---

## 🧱 Folder Structure

nlp_to_pseudocode/
├── app.py # Streamlit main app
├── modules/
│ ├── lexer.py # Tokenizer logic
│ ├── parser.py # Intent detection logic
│ └── generator.py # Pseudocode template generator
├── requirements.txt # Project dependencies
└── README.md # Project documentation


---

## 🧠 How It Works

| **Phase** | **File** | **Description** |
|------------|-----------|-----------------|
| Lexical Analysis | `modules/lexer.py` | Splits natural input into tokens using string methods & regex. |
| Syntax & Semantic Analysis | `modules/parser.py` | Detects the user's intent (e.g., find largest, sum, factorial) using pattern matching rules. |
| Code Generation | `modules/generator.py` | Maps intent to a formatted pseudocode template. |
| GUI Frontend | `app.py` | Streamlit interface that connects all modules and displays output beautifully. |

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/nlp_to_pseudocode.git
cd nlp_to_pseudocode

### 2️⃣ Create Virtual Environment (Optional but Recommended)
python -m venv venv
# Activate it:
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

### 3️⃣ Install Dependencies
pip install -r requirements.txt
✅ requirements.txt should contain:
streamlit


### 4️⃣ Run the App
streamlit run app.py

The Streamlit server will start automatically and show a local URL like:

Local URL: http://localhost:8501

Open that link in your browser to use the converter.

## 🎓 Use Case in Compiler Design

This project visually demonstrates three major compiler phases:

Lexical Analysis → Token generation from input text

Syntax/Semantic Analysis → Rule-based intent detection

Code Generation → Template-based pseudocode creation

These phases mirror real compiler steps, but in a simplified, human-readable form.
It helps explain how high-level natural instructions are structured and interpreted by compilers.

## 🧩 Supported Intents (as per parser.py)

find_largest

find_smallest

find_sum

find_average

count_even

count_odd

sort_list

reverse_list

search_element

find_factorial

check_prime

## 🌱 Future Enhancements

🚀 Add voice input (speech-to-text)
🧠 Integrate NLP libraries like spaCy for better understanding
📚 Allow pseudocode export as .txt or .pdf
🔁 Add nested control structure support
🎨 Improve GUI with icons and light/dark themes

## 📜 License

This project is released under the MIT License.
Feel free to fork, modify, and use it for learning or research purposes.

## ⭐ Show Your Support

If you like this project, don’t forget to star 🌟 the repository and share it with your classmates!
It’s a great reference for Compiler Design and Natural Language Processing mini-projects.