# Language Translation Tool

> A Python-based application that translates text between languages using an external translation API.
> Developed as part of the **CodeAlpha Artificial Intelligence Internship**.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Status](https://img.shields.io/badge/Status-Implemented-brightgreen)
![Internship](https://img.shields.io/badge/CodeAlpha-AI%20Internship-green)

---

## Table of Contents

1. [Project Description](#project-description)
2. [Project Objectives](#project-objectives)
3. [Features](#features)
4. [Technologies Used](#technologies-used)
5. [Application Workflow](#application-workflow)
6. [Project Structure](#project-structure)
7. [Prerequisites](#prerequisites)
8. [Installation and Setup](#installation-and-setup)
9. [API Configuration](#api-configuration)
10. [How to Run the Application](#how-to-run-the-application)
11. [How to Use the Application](#how-to-use-the-application)
12. [Example Translation](#example-translation)
13. [Screenshots](#screenshots)
14. [Error Handling](#error-handling)
15. [Future Enhancements](#future-enhancements)
16. [Project Limitations](#project-limitations)
17. [Internship Information](#internship-information)
18. [GitHub Repository Information](#github-repository-information)
19. [License](#license)

---

## Project Description

The **Language Translation Tool** is a Python application that lets users type or paste text, choose a source language and a target language, and receive a translation. The application does not translate text on its own. Instead, it sends the user's text to an external translation API and displays the response it receives.

This project was created as a learning exercise to practice:

- Building a simple user interface
- Working with third-party REST APIs
- Handling user input and API responses
- Managing credentials securely
- Writing clear technical documentation

---

## Project Objectives

- Build a user interface where users can enter text to translate.
- Allow users to select a **source language** and a **target language**.
- Integrate with a translation API (for example, Google Cloud Translation or Microsoft Translator).
- Send the input text to the API and receive the translated text.
- Display the translated result clearly to the user.
- Handle common errors gracefully (empty input, network problems, invalid credentials).
- Keep API credentials out of the source code by using environment variables.

---

## Features

> **Note:** The table below separates the core requirements of the internship task from optional or planned items. Update the **Status** column to match the actual state of your project before publishing.

| Feature | Description | Status |
|---------|-------------|--------|
| Text input interface | Users can type or paste text with a live 500-byte counter | Implemented |
| Source language selection | Users choose the language of the input text (16 languages) | Implemented |
| Target language selection | Users choose the language to translate into (16 languages) | Implemented |
| Translation API integration | Connects over HTTPS to the MyMemory Translation API | Implemented |
| Send text and receive translation | Input is sent to the API and the translated text is extracted | Implemented |
| Display translated result | Translated text is shown in a read-only output area | Implemented |
| Clear button | Resets input, output, and status messages | Implemented |
| Copy to clipboard | Copies translated output using `pyperclip` | Implemented |
| Basic error handling | Plain-language messages for empty input, 500-byte limit, same language, network, timeout, and quota errors | Implemented |
| Secure credential handling | Optional `MYMEMORY_EMAIL` and `MYMEMORY_API_KEY` loaded from `.env` | Implemented |

Additional ideas that are **not** part of the current scope are listed under [Future Enhancements](#future-enhancements).

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Main programming language |
| **Streamlit** | Browser-based user interface |
| **MyMemory Translation API** | External pre-trained translation service (`https://api.mymemory.translated.net/get`) |
| **requests** | Sends HTTPS requests to the MyMemory API |
| **python-dotenv** | Loads optional environment variables from a local `.env` file |
| **pyperclip** | Copies translated output to the system clipboard |
| **unittest** | Automated unit testing for validation and API error handling |
| **Git & GitHub** | Version control and project hosting |

---

## Application Workflow

The diagram below shows how data moves through the application.

```text
┌──────────────┐     ┌────────────────────────┐     ┌──────────────────┐
│     User     │ --> │  Enters text, selects  │ --> │  Application     │
│              │     │  source & target lang  │     │  validates input │
└──────────────┘     └────────────────────────┘     └────────┬─────────┘
                                                             │
                                                             v
┌──────────────┐     ┌────────────────────────┐     ┌──────────────────┐
│  Translated  │ <-- │  Application parses    │ <-- │  Translation API │
│  text shown  │     │  the API response      │     │  processes text  │
└──────────────┘     └────────────────────────┘     └──────────────────┘
```

**Step-by-step:**

1. The user enters text in the input area.
2. The user selects the source language and the target language.
3. The user clicks the translate button (or equivalent action).
4. The application checks that the input is valid (for example, not empty).
5. The application sends the text and language codes to the translation API.
6. The API returns the translated text (or an error).
7. The application displays the translation, or shows a clear error message.

---

## Project Structure

The following is a **suggested** folder structure. Adjust it to match your actual project.

```text
CodeAlpha_Language-Translation-Tool-/
│
├── src/                      # Application source code
│   ├── __init__.py           # Marks src as a Python package
│   ├── main.py               # Entry point of the Streamlit application
│   ├── ui.py                 # Streamlit user interface
│   ├── translator.py         # MyMemory API client, validation, and error handling
│   ├── config.py             # Loads .env settings and request limits
│   └── languages.py          # Supported language names and ISO codes
│
├── tests/                    # Automated unit tests
│   ├── __init__.py           # Marks tests as a Python package
│   └── test_translator.py    # unittest suite for validation and API error handling
│
├── assets/
│   └── screenshots/          # Screenshots captured from the running app
│
├── .env.example              # Safe template showing optional environment variables
├── .gitignore                # Files and folders Git should ignore
├── requirements.txt          # Python dependencies
├── PRD.md                    # Product Requirements Document
└── README.md                 # Project documentation
```

| Path | Description |
|------|-------------|
| `src/main.py` | Starts the Streamlit application |
| `src/ui.py` | Contains the browser-based user interface |
| `src/translator.py` | Validates input and handles MyMemory API requests/responses |
| `src/config.py` | Reads configuration and optional `.env` variables |
| `src/languages.py` | Maps language names to MyMemory ISO/RFC3066 codes |
| `tests/test_translator.py` | Unit tests using Python's built-in `unittest` |
| `.env.example` | Safe template for optional MyMemory environment variables |
| `requirements.txt` | Lists the packages to install |

---

## Prerequisites

Before you begin, make sure you have the following:

- **Python 3.9 or higher** — [Download Python](https://www.python.org/downloads/)
- **pip** (included with Python)
- **Git** — [Download Git](https://git-scm.com/downloads)
- An active internet connection (MyMemory's free anonymous tier works without an API key for up to 5,000 characters/day)

Check your installed versions in **Command Prompt** or **PowerShell**:

```bash
python --version
pip --version
git --version
```

---

## Installation and Setup

The commands below are written for **Windows** (Command Prompt / PowerShell).

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repository-name>.git
cd <your-repository-name>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Command Prompt:**

```bash
venv\Scripts\activate
```

**PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

> If PowerShell blocks the script, run this once and try again:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

When activated, you will see `(venv)` at the start of your terminal line.

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## API Configuration

This project uses the **MyMemory Translation API** (`https://api.mymemory.translated.net/get`), which works **without an API key** in anonymous mode (up to **5,000 characters/day** and **500 UTF-8 bytes per request**).

If you want a higher daily quota (**50,000 characters/day**), you can optionally configure your email address (and optional private key) in a local `.env` file. **Never write credentials directly in source code and never commit `.env` to GitHub.**

### Step 1: Create a `.env` file (optional)

1. Copy the example file:

   ```bash
   copy .env.example .env
   ```

2. Open `.env` in a text editor and update the values:

   ```text
   MYMEMORY_EMAIL=your_real_email@example.com
   MYMEMORY_API_KEY=
   ```

### Step 2: Set environment variables for a single PowerShell session (alternative)

```powershell
$env:MYMEMORY_EMAIL="your_real_email@example.com"
```

### Step 3: Protect your credentials

Make sure `.gitignore` contains:

```text
.env
venv/
__pycache__/
```

**Security checklist:**

- [ ] `.env` is listed in `.gitignore`
- [ ] No API key appears anywhere in the source code
- [ ] Only `.env.example` (with fake values) is committed
- [ ] If a key is ever exposed publicly, revoke it immediately and generate a new one

---

## How to Run the Application

1. Open a terminal in the project folder.
2. Activate the virtual environment:

   ```powershell
   venv\Scripts\Activate.ps1
   ```

3. *(Optional)* Confirm your `.env` file is configured if you want the 50,000 chars/day tier.
4. Start the Streamlit application:

   ```powershell
   streamlit run src/main.py
   ```

   Or run directly without activating the virtual environment:

   ```powershell
   venv\Scripts\streamlit.exe run src/main.py
   ```

5. Run the automated unit tests:

   ```powershell
   venv\Scripts\python.exe -m unittest discover -s tests -v
   ```

---

## How to Use the Application

1. **Launch** the application using the steps above.
2. **Enter text** in the input area.
3. **Select the source language** (the language your text is written in).
4. **Select the target language** (the language you want to translate into).
5. **Click the translate button** to send your request.
6. **Read the result** in the output area.
7. To translate something new, replace the input text or change the languages and translate again.

---

## Example Translation

| Field | Value |
|-------|-------|
| **Source Language** | English |
| **Target Language** | Spanish |
| **Input Text** | `Good morning, how are you?` |
| **Expected Output** | `Buenos días, ¿cómo estás?` |

> This is an illustrative example. Actual output may vary slightly depending on the translation provider.

---

## Screenshots

> Add your own screenshots to the `assets/screenshots/` folder and update the paths below. Do not publish this section with placeholder text still in place.

### Main Interface

```markdown
![Main Interface](assets/screenshots/main-interface.png)
```

`[Screenshot placeholder: main application window]`

### Language Selection

```markdown
![Language Selection](assets/screenshots/language-selection.png)
```

`[Screenshot placeholder: source and target language dropdowns]`

### Translation Result

```markdown
![Translation Result](assets/screenshots/translation-result.png)
```

`[Screenshot placeholder: translated output displayed]`

### Error Message Example

```markdown
![Error Message](assets/screenshots/error-message.png)
```

`[Screenshot placeholder: error message shown to the user]`

---

## Error Handling

The application is intended to handle the situations below. Confirm each one against your implementation before publishing.

| Situation | Expected Behavior |
|-----------|-------------------|
| Empty input text | Ask the user to enter some text |
| Same source and target language | Warn the user or skip the request |
| Missing API key | Show a message explaining that credentials are not configured |
| Invalid or expired API key | Show an authentication error message |
| No internet connection | Show a connection error message |
| API quota or rate limit exceeded | Inform the user to try again later |
| Unexpected API response | Show a generic error without crashing |

### Troubleshooting

| Problem | Possible Solution |
|---------|-------------------|
| `python` is not recognized | Reinstall Python and tick **Add Python to PATH** |
| `ModuleNotFoundError` | Activate the virtual environment, then run `pip install -r requirements.txt` |
| Authentication error | Check that your environment variable name and value are correct |
| Translation not returned | Check your internet connection and your API usage limits |

---

## Future Enhancements

> The items below are **ideas for future work**. They are **not** part of the current version unless stated otherwise.

- Automatic source language detection
- Translation history
- Support for translating text files
- Text-to-speech for translated output
- Light and dark themes
- Support for more languages
- Deployment as a hosted web application

---

## Project Limitations

- Requires an active internet connection.
- Depends on a third-party API, so availability, speed, and accuracy are outside this project's control.
- Free API tiers usually have usage limits.
- Machine translation may not capture idioms, slang, or cultural context correctly.
- Very long text may exceed API request limits.
- Supported languages depend on the chosen API provider.
- This is a student internship project and is not intended for production or sensitive data.

---

## Internship Information

| Detail | Information |
|--------|-------------|
| **Organization** | CodeAlpha |
| **Internship Program** | Artificial Intelligence Internship |
| **Project / Task** | Language Translation Tool |
| **Intern Name** | `Varshika G` |
| **Internship Duration** | `20 November 2026 – 20 December 2026` |

This project was completed as a task for the CodeAlpha Artificial Intelligence Internship. It demonstrates practical skills in Python programming, API integration, user interface design, and documentation.

---

## GitHub Repository Information

| Detail | Information |
|--------|-------------|
| **Repository Name** | `CodeAlpha_Language-Translation-Tool` |
| **Repository URL** | `https://github.com/varshika-28/CodeAlpha_Language-Translation-Tool` |
| **Author** | `Varshika` |
| **GitHub Profile** | `https://github.com/varshika-28` |
| **LinkedIn** *(optional)* | `https://www.linkedin.com/in/varshika-g-7a7a833a2/` |
| **Contact** *(optional)* | `sec24cb078@sairamtap.edu.in` |

---

## License

**No license has been added to this repository yet.**

Without a license, others have no automatic permission to use, copy, or modify the code. For a student or portfolio project, the **MIT License** is a common and simple choice because it allows others to use and learn from the code while keeping your copyright notice.

If you decide to add a license:

1. Choose a license at [choosealicense.com](https://choosealicense.com/).
2. Add a `LICENSE` file to the root of the repository.
3. Update this section to name the license you selected.

---

## Acknowledgements

- [CodeAlpha](https://www.codealpha.tech/) for the internship opportunity and project guidance.
- [MyMemory Translation API](https://mymemory.translated.net/doc/spec.php) documentation.

---

*If you find this project helpful, feel free to star the repository once it is published.*
