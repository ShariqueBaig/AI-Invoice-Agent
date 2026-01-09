# 🤖 AI Invoice Agent: Automated Extraction & Accounting

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Gemini API](https://img.shields.io/badge/Gemini-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An intelligent accounting automation system that uses Google's **Gemini 3 Flash** model to extract structured data from invoice images and manage expenses efficiently.

---

## 🌟 Key Features

- **Automated Data Extraction**: Leverages state-of-the-art vision LLMs to extract date, vendor, items, and totals.
- **Interactive Dashboard**: Real-time financial overview with spending charts and categorical breakdowns.
- **Editable Line Items**: Review and refine extracted data before saving to the database.
- **Accounting Integration**: Automatically appends processed invoices to a centralized `expenses.csv`.
- **Category Intelligence**: Smart classification of expenses (Food, Travel, Tech, etc.).

---

## 🛠️ Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/) for a sleek, responsive UI.
- **AI Core**: [Google Gemini 3 Flash](https://ai.google.dev/) for high-accuracy OCR and structured data extraction.
- **Data Engine**: [Pandas](https://pandas.pydata.org/) for transaction management and analytics.
- **Image Processing**: [PIL (Pillow)](https://python-pillow.org/) for handling invoice images.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.8 or higher.
- A Google AI Studio API Key. Get one [here](https://aistudio.google.com/app/apikey).

### 2. Installation
Clone the repository and install dependencies:
```bash
git clone https://github.com/your-username/ai-invoice-agent.git
cd ai-invoice-agent
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory and add your Gemini API Key:
```env
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the Application
```bash
streamlit run app.py
```

---

## 📊 Usage Guide

1. **Upload**: Drag and drop an invoice image (JPG, PNG, JPEG).
2. **Analyze**: Click "Process Invoice" and wait for the AI to extract details.
3. **Review**: Check the extracted fields and make any necessary adjustments to the line items.
4. **Save**: Click "Save to Database" to record the expense.
5. **Analyze**: View the "Financial Overview" section to track your spending.

---

## 📂 Project Structure

```text
├── app.py              # Main Streamlit application & UI logic
├── invoice_agent.py    # AI logic & CSV interaction wrapper
├── check_models.py     # Utility script to verify Gemini API access
├── requirements.txt    # Project dependencies
├── .env                # API Keys (git-ignored)
├── expenses.csv        # Local database (git-ignored)
└── LICENSE             # MIT License
```

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**. Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 📞 Contact

**Sharique** - [GitHub Profile](https://github.com/your-username)  
*Project Link: [https://github.com/your-username/ai-invoice-agent](https://github.com/your-username/ai-invoice-agent)*

---
*Developed during the Winter Internship Task 1.*
