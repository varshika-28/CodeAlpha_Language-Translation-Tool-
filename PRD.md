# Product Requirements Document (PRD)

## 1. Project Title

**Language Translation Tool**

| Field | Details |
|-------|---------|
| **Document Version** | 1.0 |
| **Document Status** | Implemented (v1.0) |
| **Author** | `[Your Name]` |
| **Program** | CodeAlpha Artificial Intelligence Internship |
| **Last Updated** | `[Date]` |

---

## 2. Project Overview

The Language Translation Tool is a Python-based application that lets a user enter text, choose a source language and a target language, and receive a translation. The application does not contain its own translation model. It sends the user's text to an existing, pre-trained translation service through a web API and displays the response.

The project is developed as a task in the CodeAlpha Artificial Intelligence Internship. Its focus is on practical software engineering skills: building a user interface, integrating a third-party REST API, validating input, handling errors, and managing credentials securely.

> **Important:** No model training, fine-tuning, or dataset preparation is part of this project. All translation is performed by an external, pre-trained service.

**Current project status:** Implemented and tested using Streamlit and the MyMemory Translation API.

---

## 3. Problem Statement

People often need quick translations of short texts such as sentences, messages, or study material. Searching for a translation website each time is inconvenient, and learners may want a small, focused tool they can understand and extend.

This project addresses the need for a simple, easy-to-use application that:

- Accepts text from the user.
- Lets the user pick the source and target languages.
- Returns a readable translation without requiring the user to understand how the API works.

For the intern, the project also addresses the learning need of building an end-to-end application that connects a user interface to a real external service.

---

## 4. Project Objectives

| ID | Objective | Type |
|----|-----------|------|
| OBJ-1 | Provide a user interface for entering text to translate | Mandatory |
| OBJ-2 | Allow selection of source and target languages | Mandatory |
| OBJ-3 | Integrate with an external translation API | Mandatory |
| OBJ-4 | Send input text to the API and receive the translated response | Mandatory |
| OBJ-5 | Display the translated text clearly | Mandatory |
| OBJ-6 | Handle errors and invalid input gracefully | Quality goal |
| OBJ-7 | Protect API credentials using environment variables | Quality goal |
| OBJ-8 | Allow copying of translated text | Optional |
| OBJ-9 | Provide text-to-speech for translated text | Optional |
| OBJ-10 | Deliver clear documentation (README, PRD) | Deliverable |

---

## 5. Target Users

| User Group | Description | Primary Need |
|------------|-------------|--------------|
| Students and language learners | People studying or practicing a language | Quick translation of words and sentences |
| General users | Anyone needing a short translation | A simple, fast interface |
| Internship evaluators | CodeAlpha reviewers | Clear evidence that all mandatory requirements are met |
| Fellow developers | Students who read or extend the code | Readable code and clear documentation |

**Assumptions about users:**

- Users can operate a basic desktop or web interface.
- Users have an internet connection.
- Users do not need technical knowledge of APIs.

---

## 6. Scope of the Project

### 6.1 In-Scope Features

**Mandatory (CodeAlpha requirements)**

| ID | Feature |
|----|---------|
| M-1 | Text input interface |
| M-2 | Source language selection |
| M-3 | Target language selection |
| M-4 | Integration with an external translation API |
| M-5 | Sending text to the API and receiving the translated text |
| M-6 | Clear display of the translated result |

**Supporting features (needed for a reliable application)**

| ID | Feature |
|----|---------|
| S-1 | Input validation (for example, empty text) |
| S-2 | User-friendly error messages |
| S-3 | API key stored in environment variables |
| S-4 | Basic project documentation |

**Optional enhancements (implemented only if time permits)**

| ID | Feature | Notes |
|----|---------|-------|
| O-1 | Copy translated text to clipboard | Specified by CodeAlpha as optional |
| O-2 | Text-to-speech for translated text | Specified by CodeAlpha as optional |

### 6.2 Out-of-Scope Features

The following will **not** be built in the current version:

- Training or fine-tuning any machine learning or translation model
- Building a custom translation engine or dataset
- User accounts, login, or authentication
- Cloud deployment or hosting
- Translation of documents, PDFs, images, or audio input
- Real-time or live conversation translation
- Offline translation
- Mobile application
- Translation history storage or database
- Paid-tier or billing management features

---

## 7. Functional Requirements

Priority key: **Must** = mandatory CodeAlpha requirement or essential for it to work; **Should** = important for quality; **Could** = optional.

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-1 | The system shall provide a text input area where the user can type or paste text. | Must |
| FR-2 | The system shall provide a control to select the source language. | Must |
| FR-3 | The system shall provide a control to select the target language. | Must |
| FR-4 | The system shall provide a button or action to start translation. | Must |
| FR-5 | The system shall send the input text, source language, and target language to the selected translation API. | Must |
| FR-6 | The system shall receive the API response and extract the translated text. | Must |
| FR-7 | The system shall display the translated text in a clearly visible output area. | Must |
| FR-8 | The system shall validate that the input text is not empty before sending a request. | Must |
| FR-9 | The system shall display a clear error message if translation fails. | Must |
| FR-10 | The system shall read API credentials from environment variables, not from source code. | Must |
| FR-11 | The system should warn the user if the source and target languages are the same. | Should |
| FR-12 | The system should indicate that a translation is in progress (for example, a status message). | Should |
| FR-13 | The system should limit input length to a defined maximum (see NFR section). | Should |
| FR-14 | The system should allow the user to clear the input and output. | Should |
| FR-15 | The system could provide a button to copy the translated text to the clipboard. | Could (optional) |
| FR-16 | The system could provide a button to read the translated text aloud using text-to-speech. | Could (optional) |
| FR-17 | The system could support automatic source-language detection, if the chosen API supports it. | Could (optional, not required) |

---

## 8. Non-Functional Requirements

| ID | Category | Requirement |
|----|----------|-------------|
| NFR-1 | Usability | A first-time user shall be able to complete a translation without instructions. |
| NFR-2 | Performance | The application shall show the result as soon as the API responds. Typical response time depends on the provider and network (target: a few seconds for short text under normal conditions). |
| NFR-3 | Reliability | The application shall not crash on invalid input, network failure, or unexpected API responses. |
| NFR-4 | Security | API keys shall never appear in source code or in the Git repository. |
| NFR-5 | Maintainability | Code shall be organized into separate modules (UI, API logic, configuration). |
| NFR-6 | Readability | Code shall include meaningful names and comments, following PEP 8 style guidelines. |
| NFR-7 | Portability | The application shall run on Windows with Python 3.9 or higher. (Other operating systems are not formally tested.) |
| NFR-8 | Documentation | A README and this PRD shall be provided. |
| NFR-9 | Input limit | Maximum input length is **500 UTF-8 bytes per request** (MyMemory `GET ?q=` limit). |
| NFR-10 | Cost | The project shall use a free tier or free credits where possible. Usage limits are determined by the provider. |

---

## 9. Technology Stack

Only Python is fixed. All other choices are **pending** until the intern decides.

| Layer | Option(s) | Decision |
|-------|-----------|----------|
| Programming language | Python 3.9+ | **Selected** |
| User interface | Streamlit (browser-based) | **Selected** |
| HTTP / API access | `requests` library | **Selected** |
| Translation API | MyMemory Translation API (`https://api.mymemory.translated.net/get`) | **Selected** |
| Environment variable loading | `os.environ` + `python-dotenv` | **Selected** |
| Text-to-speech (optional) | Deferred (excluded from v1.0) | **Deferred** |
| Clipboard (optional) | `pyperclip` | **Selected (Copy to Clipboard)** |
| Testing | `unittest` (built-in) | **Selected** |
| Version control | Git and GitHub | **Selected** |
| Dependency management | `pip` and `requirements.txt`, with a virtual environment (`venv`) | **Selected** |

### UI Framework Comparison (to support the decision)

| Framework | Pros | Cons |
|-----------|------|------|
| Tkinter | Included with Python, no extra install, simple for beginners | Basic appearance |
| Streamlit | Very quick to build, modern look in the browser | Extra dependency, runs through a local web server |
| Flask | Flexible, teaches web concepts | Requires HTML/CSS knowledge, more setup |

---

## 10. Translation API Integration Requirements

### 10.1 Candidate API Providers

The final provider is **pending**. Details such as pricing, free-tier limits, and supported languages change over time and must be verified on each provider's official documentation before selection.

| Provider | Notes |
|----------|-------|
| Google Cloud Translation API | Widely used and well documented. Requires a Google Cloud account and billing setup; check current free-tier terms. |
| Microsoft Translator (Azure AI Translator) | Requires an Azure account; check current free-tier terms and the required headers (such as key and region). |
| Other REST-based translation services | Possible alternatives if they meet the criteria below. Verify terms of use and reliability. |

### 10.2 Provider Selection Criteria

| Criterion | What to check |
|-----------|---------------|
| Official documentation | Is it clear and does it include Python examples? |
| Free tier or credits | Is it sufficient for development and testing? |
| Account requirements | Does it need a credit card or billing account? |
| Language support | Does it support the languages the project will offer? |
| Request limits | What are the maximum characters per request and rate limits? |
| Authentication method | API key, token, or other? How complex is it to set up? |
| Terms of use | Is it permitted for this type of student project? |

**Selected provider:** MyMemory Translation API (`https://api.mymemory.translated.net/get`)
**Date of decision:** 2026-12-01

### 10.3 Integration Requirements

| ID | Requirement |
|----|-------------|
| API-1 | The application shall send translation requests over HTTPS. |
| API-2 | A request shall include the text, the source language code, and the target language code, in the format required by the chosen provider. |
| API-3 | The application shall read the API key (and any other required settings, such as region or endpoint) from environment variables. |
| API-4 | The application shall set a timeout on API requests so the interface does not wait indefinitely. |
| API-5 | The application shall check the response status before reading the result. |
| API-6 | The application shall extract only the translated text from the response and display it. |
| API-7 | API-specific logic shall be placed in its own module so that the provider can be replaced with minimal changes. |
| API-8 | The application shall map user-friendly language names (for example, "Spanish") to the language codes the provider expects (for example, `es`). |
| API-9 | The list of supported languages shall be limited to languages confirmed in the chosen provider's documentation. |

### 10.4 Integration Status

| Item | Status |
|------|--------|
| Provider selected | Completed (MyMemory Translation API) |
| API account created | Optional (anonymous mode works; `MYMEMORY_EMAIL` supported for 50k chars/day) |
| Credentials configured | Optional via `.env` (`MYMEMORY_EMAIL`, `MYMEMORY_API_KEY`) |
| Integration implemented | Completed (`src/translator.py`) |
| Integration tested | Completed (`tests/test_translator.py` + live API verification) |

*This table must be updated as work progresses.*

---

## 11. User Interface Requirements

The exact layout depends on the UI framework chosen. The requirements below apply to any framework.

| ID | Requirement |
|----|-------------|
| UI-1 | The interface shall have a clearly labeled multi-line text input area. |
| UI-2 | The interface shall have a labeled control (such as a dropdown) for the source language. |
| UI-3 | The interface shall have a labeled control for the target language. |
| UI-4 | The interface shall have a clearly labeled **Translate** button. |
| UI-5 | The interface shall have a separate, clearly labeled output area for the translated text. |
| UI-6 | The output area shall not allow accidental editing of the result (read-only), unless a design decision states otherwise. |
| UI-7 | Error and status messages shall be displayed in a visible location and written in plain language. |
| UI-8 | Text shall be readable (adequate font size and contrast). |
| UI-9 | Optional: a **Copy** button next to the output area. |
| UI-10 | Optional: a **Speak** button next to the output area. |

### Suggested Layout (wireframe)

```text
┌──────────────────────────────────────────────────────┐
│                 Language Translation Tool            │
├──────────────────────────────────────────────────────┤
│  Source Language: [ Dropdown ▼ ]                     │
│  ┌────────────────────────────────────────────────┐  │
│  │ Enter text here...                             │  │
│  │                                                │  │
│  └────────────────────────────────────────────────┘  │
│                                                      │
│  Target Language: [ Dropdown ▼ ]                     │
│                                                      │
│        [ Translate ]     [ Clear ]                   │
│                                                      │
│  Status / Error message area                         │
│                                                      │
│  Translated Text:                                    │
│  ┌────────────────────────────────────────────────┐  │
│  │ (translation appears here)                     │  │
│  └────────────────────────────────────────────────┘  │
│                                                      │
│        [ Copy ]*     [ Speak ]*       (* optional)   │
└──────────────────────────────────────────────────────┘
```

---

## 12. Application Workflow

### 12.1 Main Flow

```text
Start
  │
  ▼
User enters text
  │
  ▼
User selects source and target languages
  │
  ▼
User clicks "Translate"
  │
  ▼
Validate input ──(invalid)──► Show error message ──► Return to input
  │ (valid)
  ▼
Build API request (text + language codes + credentials)
  │
  ▼
Send request to translation API
  │
  ▼
Response received? ──(no / error)──► Show error message ──► Return to input
  │ (yes)
  ▼
Extract translated text
  │
  ▼
Display translation
  │
  ▼
(Optional) Copy or Speak
  │
  ▼
End / user starts a new translation
```

### 12.2 Step Description

| Step | Description |
|------|-------------|
| 1 | The user enters text in the input area. |
| 2 | The user selects the source and target languages. |
| 3 | The user triggers translation. |
| 4 | The application validates the input and the configuration (for example, that the API key exists). |
| 5 | The translation module builds and sends the API request. |
| 6 | The API returns a response or an error. |
| 7 | The application parses the response. |
| 8 | The result or an error message is shown to the user. |

---

## 13. System Architecture

### 13.1 Architecture Style

A simple **layered architecture** with a client-side application calling an external service. No backend server of our own, database, or machine learning component is required. (If Flask is chosen, a small local web server is used only to serve the interface.)

### 13.2 High-Level Diagram

```text
┌─────────────────────────────────────────────────────────┐
│                     User's Computer                     │
│                                                         │
│  ┌───────────────────┐                                  │
│  │   UI Layer        │  Text input, language selection, │
│  │   (ui module)     │  result display, messages        │
│  └─────────┬─────────┘                                  │
│            │                                            │
│  ┌─────────▼─────────┐     ┌──────────────────────┐     │
│  │  Application      │────►│  Config Module       │     │
│  │  Logic            │     │  (reads environment  │     │
│  │  (main module)    │     │   variables)         │     │
│  └─────────┬─────────┘     └──────────────────────┘     │
│            │                                            │
│  ┌─────────▼─────────┐                                  │
│  │  Translation      │  Builds requests, handles        │
│  │  Service Module   │  responses and API errors        │
│  └─────────┬─────────┘                                  │
└────────────┼────────────────────────────────────────────┘
             │ HTTPS
             ▼
   ┌───────────────────────────┐
   │  External Translation API │
   │  (provider pending)       │
   │  Pre-trained model        │
   └───────────────────────────┘
```

### 13.3 Component Responsibilities

| Component | Responsibility |
|-----------|----------------|
| UI module | Displays the interface, collects input, shows output and messages |
| Main module | Starts the application and connects the UI with the translation logic |
| Translation service module | Sends requests to the API, parses responses, converts failures into clear errors |
| Config module | Loads API key and settings from environment variables |
| Language mapping | Stores supported languages and their codes |
| Optional: TTS / clipboard helpers | Only present if optional features are built |

### 13.4 Suggested Folder Structure

```text
language-translation-tool/
├── src/
│   ├── main.py
│   ├── ui.py
│   ├── translator.py
│   ├── config.py
│   └── languages.py
├── tests/
├── assets/
│   └── screenshots/
├── docs/
│   └── PRD.md
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*This structure is a suggestion and may change during implementation.*

---

## 14. Error Handling and Validation

### 14.1 Input Validation

| ID | Rule | Behavior |
|----|------|----------|
| VAL-1 | Input text must not be empty or contain only spaces. | Show message: ask the user to enter text. |
| VAL-2 | Input length must not exceed the defined maximum. | Show message with the allowed limit. |
| VAL-3 | A source language and a target language must be selected. | Ask the user to select both. |
| VAL-4 | Source and target languages should not be identical. | Warn the user. |

### 14.2 Error Scenarios

| ID | Scenario | Expected Behavior |
|----|----------|-------------------|
| ERR-1 | API key missing | Show a message that credentials are not configured. Do not crash. |
| ERR-2 | API key invalid or expired | Show an authentication error message. |
| ERR-3 | No internet connection | Show a connection error message. |
| ERR-4 | Request timeout | Show a timeout message and allow retry. |
| ERR-5 | Rate limit or quota exceeded | Show a message to try again later. |
| ERR-6 | Unsupported language pair | Show a message that the combination is not supported. |
| ERR-7 | Unexpected or malformed API response | Show a generic error and keep the application running. |
| ERR-8 | Server error from provider | Show a message that the service is temporarily unavailable. |

### 14.3 Error Message Guidelines

- Use plain, non-technical language.
- Explain what happened and, where possible, what the user can do next.
- Do not display API keys, full request headers, or raw stack traces to the user.
- Technical details may be logged for debugging, but logs must not contain secrets.

---

## 15. Security Requirements

| ID | Requirement |
|----|-------------|
| SEC-1 | API keys and other secrets shall be stored in environment variables or a local `.env` file. |
| SEC-2 | API keys shall never be written in source code, comments, documentation, screenshots, or commit messages. |
| SEC-3 | The `.env` file shall be listed in `.gitignore` and shall never be committed. |
| SEC-4 | A `.env.example` file with placeholder values only shall be provided so others know which variables are needed. |
| SEC-5 | All communication with the API shall use HTTPS. |
| SEC-6 | The application shall not print or log API keys. |
| SEC-7 | If a key is accidentally committed, revoke the exposed key immediately and rotate credentials. |
