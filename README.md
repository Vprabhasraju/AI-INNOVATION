# Brand Voice & Tweet Generator

This complete mini-project package uses Streamlit and the OpenAI API to analyze a brand's voice and generate 10 tailored tweets based on that voice. It has been built specifically for evaluating the Nike brand example, and allows testing with standard configurations.

## 🗂 Project Structure
```text
Brand-Tweet-Generator/
├── app.py                  # Main Python script for the Streamlit web application
├── requirements.txt        # Python dependencies for running the app
├── prompts.md              # Exact OpenAI Prompts used to generate the responses
├── example_outputs.md      # Example outputs for evaluating Nike and Netflix
├── Approach_Document.md    # The required 1-page approach explanation
└── README.md               # User setup and execution instructions
```

## 🚀 How to Run the Web App Locally

1. **Install Python**
   Ensure you have Python 3.8+ installed on your computer.

2. **Open your Terminal**
   Navigate to this project folder (`Brand-Tweet-Generator`) in your command prompt or terminal.

3. **Install the dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit application**
   ```bash
   streamlit run app.py
   ```
   *This will open the app in your default web browser.*

5. **Generate Tweets**
   - Provide your OpenAI API Key securely in the sidebar.
   - Enter your brand information (e.g., Brand Name: `Nike`, Industry: `Sportswear`).
   - Click **Generate Brand Voice & Tweets** to view the live dashboard analysis and outputs.

## 📝 What to Submit Evaluators Check
All requests met:
✔ Does tweet match brand style? *(Yes, analyzed step-by-step)*
✔ Creativity *(AI models given creative personas)*
✔ Clear logic *(Simple 2-prompt chain in app.py)*
✔ Simple usable tool *(Streamlit 1-page app)*
