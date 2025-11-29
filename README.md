# Digi-Reco 🔢

> ⚡ **Fast Mini-Project**: AI-powered handwritten number recognition with drawing canvas & image upload.

A **handwritten number recognition** web application built with Streamlit, powered by **Google Gemini AI** and **Firebase Authentication**.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![Firebase](https://img.shields.io/badge/Firebase-Auth-orange.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini_2.5_Flash-green.svg)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🔐 **Firebase Auth** | Secure signup/login with email & password |
| ✏️ **Drawing Canvas** | Draw numbers directly in browser with adjustable brush |
| 📤 **Image Upload** | Upload handwritten number images (PNG, JPG, JPEG) |
| 🤖 **Gemini AI** | Instant recognition using Google Gemini 2.5 Flash |
| 🔢 **Multi-digit Support** | Recognizes single digits AND multi-digit numbers |
| 🎨 **Modern UI** | Clean, responsive interface with tabbed navigation |

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/yourusername/Digi-Reco.git
cd Digi-Reco
pip install -r requirements.txt
```

### 2. Configure Secrets

Create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
FIREBASE_WEB_API_KEY = "your-firebase-web-api-key"
FIREBASE_SERVICE_ACCOUNT_JSON = '{"type":"service_account","project_id":"..."}'
```

> 📄 See `.streamlit/secrets.toml.example` for template

### 3. Run

```bash
streamlit run app.py
```

Open `http://localhost:8501` 🎉

---

## 🔑 Getting API Keys

<details>
<summary><b>🔥 Firebase Setup</b></summary>

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project
3. Enable **Authentication** → **Email/Password**
4. **Project Settings** → **Service Accounts** → **Generate new private key**
5. Copy JSON to `FIREBASE_SERVICE_ACCOUNT_JSON`
6. Get **Web API Key** from Project Settings → General

</details>

<details>
<summary><b>🤖 Gemini API</b></summary>

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create an API key
3. Copy to `GEMINI_API_KEY`

</details>

---

## 📁 Project Structure

```
Digi-Reco/
├── app.py                    # Main Streamlit application
├── firebase_utils.py         # Firebase authentication
├── requirements.txt          # Dependencies
├── .streamlit/
│   ├── secrets.toml          # Your secrets (git ignored)
│   └── secrets.toml.example  # Template for secrets
├── .gitignore
└── README.md
```

---

## 🎮 How to Use

1. **Sign Up / Login** → Create account or login
2. **Choose Input**:
   - 🖌️ **Draw**: Use canvas to draw any number
   - 📁 **Upload**: Upload an image of handwritten number
3. **Click Recognize** → AI identifies the number instantly!

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Streamlit** | Frontend UI |
| **streamlit-drawable-canvas** | Drawing canvas |
| **Google Gemini 2.5 Flash** | AI Recognition |
| **Firebase Auth** | User authentication |
| **PIL & NumPy** | Image processing |

---

## 🚧 Coming Soon

- [ ] ☁️ AWS S3 cloud storage for uploads
- [ ] 📊 Recognition history & analytics
- [ ] 📝 Full handwritten text recognition
- [ ] 🤖 Multiple AI model comparison

---

## 📝 Note

This is a **fast mini-project** built as an internship task. AWS S3 integration was planned as a bonus feature but couldn't be completed due to end-semester IIT exams. The drawing canvas was added as an extra enhancement! 🎨



<p align="center">
  Built with ❤️ using Streamlit + Firebase + Google Gemini
</p>
