# Language Translation Tool

> A Python-based application that translates text between languages using an external translation API.
> Developed as part of the **CodeAlpha Artificial Intelligence Internship**.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)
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
| Text input interface | Users can type or paste text to be translated | `[Update: Implemented / In Progress]` |
| Source language selection | Users choose the language of the input text | `[Update: Implemented / In Progress]` |
| Target language selection | Users choose the language to translate into | `[Update: Implemented / In Progress]` |
| Translation API integration | Connects to an external translation service | `[Update: Implemented / In Progress]` |
| Send text and receive translation | Input is sent to the API and the response is received | `[Update: Implemented / In Progress]` |
| Display translated result | Translated text is shown to the user | `[Update: Implemented / In Progress]` |
| Basic error handling | Friendly messages for common problems | `[Update: Implemented / In Progress]` |
| Secure credential handling | API key is read from an environment variable | `[Update: Implemented / In Progress]` |

Additional ideas that are **not** part of the current scope are listed under [Future Enhancements](#future-enhancements).

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Main programming language |
| **GUI / Web framework** | `[Placeholder: e.g., Tkinter, Streamlit, Flask — replace with your choice]` |
| **Translation API** | `[Placeholder: e.g., Google Cloud Translation API, Microsoft Translator — replace with your provider]` |
| **HTTP library** | `[Placeholder: e.g., requests — or the provider's official client library]` |
| **python-dotenv** *(optional)* | Loads environment variables from a local `.env` file |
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
language-translation-tool/
│
├── src/                      # Application source code
│   ├── main.py               # Entry point of the application
│   ├── translator.py         # Logic for communicating with the translation API
│   ├── ui.py                 # User interface code
│   └── config.py             # Loads settings and environment variables
│
├── assets/
│   └── screenshots/          # Screenshots used in this README
│
├── tests/                    # Test files (optional)
│
├── .env.example              # Template showing required variables (no real keys)
├── .gitignore                # Files and folders Git should ignore
├── requirements.txt          # Python dependencies
├── LICENSE                   # License file (add only after you choose a license)
└── README.md                 # Project documentation
```

| Path | Description |
|------|-------------|
| `src/main.py` | Starts the application |
| `src/translator.py` | Handles requests to and responses from the API |
| `src/ui.py` | Contains the user interface |
| `src/config.py` | Reads configuration and environment variables |
| `.env.example` | Safe template for environment variables |
| `requirements.txt` | Lists the packages to install |

---

## Prerequisites

Before you begin, make sure you have the following:

- **Python 3.9 or higher** — [Download Python](https://www.python.org/downloads/)
- **pip** (included with Python)
- **Git** — [Download Git](https://git-scm.com/downloads)
- **An account and API key** for your chosen translation provider `[Placeholder: API provider]`
- An active internet connection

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

This project needs an API key from a translation provider. **Never write your API key directly in the source code and never commit it to GitHub.**

### Step 1: Get your API credentials

1. Create an account with your chosen provider `[Placeholder: API provider]`.
2. Enable the translation service in the provider's dashboard.
3. Generate an API key (or follow the provider's authentication instructions).
4. Review the provider's pricing and free-tier limits.

### Step 2: Store credentials as environment variables

You can use **one** of the following methods.

#### Option A: Set a variable for the current session (Windows)

**Command Prompt:**

```bash
set TRANSLATION_API_KEY=your_api_key_here
```

**PowerShell:**

```powershell
$env:TRANSLATION_API_KEY="your_api_key_here"
```

This value lasts only until you close the terminal.

#### Option B: Use a `.env` file (recommended for local development)

1. Copy the example file:

   ```bash
   copy .env.example .env
   ```

2. Open `.env` in a text editor and fill in your own value:

   ```text
   TRANSLATION_API_KEY=your_api_key_here
   ```

> The variable name `TRANSLATION_API_KEY` is a placeholder. Use the exact names your code reads. Some providers may also need extra values such as a region or endpoint.

### Step 3: Protect your credentials

Make sure `.gitignore` contains at least:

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

   ```bash
   venv\Scripts\activate
   ```

3. Confirm your API key is configured (see [API Configuration](#api-configuration)).
4. Start the application:

   ```bash
   python src/main.py
   ```

> **Note:** If you use a web-based framework such as Streamlit or Flask, the run command may differ. Replace the command above with the one your project uses. For example:
> ```bash
> streamlit run src/main.py
> ```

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
- Copy-to-clipboard button
- Support for translating text files
- Text-to-speech for translated output
- Light and dark themes
- Support for more languages
- Unit tests for API and error handling logic
- Deployment as a web application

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
| **Intern Name** | `[Your Name]` |
| **Internship Duration** | `[Start Date] – [End Date]` |

This project was completed as a task for the CodeAlpha Artificial Intelligence Internship. It demonstrates practical skills in Python programming, API integration, user interface design, and documentation.

---

## GitHub Repository Information

| Detail | Information |
|--------|-------------|
| **Repository Name** | `[your-repository-name]` |
| **Repository URL** | `https://github.com/[your-username]/[your-repository-name]` |
| **Author** | `[Your Name]` |
| **GitHub Profile** | `https://github.com/[your-username]` |
| **LinkedIn** *(optional)* | `[Your LinkedIn URL]` |
| **Contact** *(optional)* | `[Your Email]` |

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
- The documentation of the translation API provider `[Placeholder: API provider]`.

---

*If you find this project helpful, feel free to star the repository once it is published.*
