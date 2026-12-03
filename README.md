# ⚡ FF Token Studio

> A sleek, fast, and modern web application to generate Free Fire (FF) Access Tokens via EAT (External Access Token). Featuring a premium dark UI, smooth animations, and seamless proxy integration.

![Version](https://img.shields.io/badge/version-2.1.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-yellow.svg)
![Flask](https://img.shields.io/badge/Flask-2.x-green.svg)
![License](https://img.shields.io/badge/license-MIT-purple.svg)

---

## 📖 Table of Contents
- [About the Project](#-about-the-project)
- [Features](#-features)
- [Folder Structure](#-folder-structure)
- [Prerequisites](#-prerequisites)
- [Installation & Local Setup](#-installation--local-setup)
- [Deployment Guide](#-deployment-guide)
- [API Information](#-api-information)
- [Disclaimer](#-disclaimer)

---

## 🚀 About the Project

**FF Token Studio** is a lightweight, full-stack web application designed to simplify the process of converting an EAT (External Access Token) into a usable Access Token. 

The frontend boasts a modern, glassmorphism-inspired dark theme with dynamic background effects. The backend is built on Python (Flask) to serve the static files and handle API proxy requests, eliminating CORS issues and ensuring smooth communication with the external token generation API.

---

## ✨ Features

- 🎨 **Premium UI/UX:** Responsive design with smooth fade-in, slide-down, and hover animations.
- 🔐 **OAuth Integration:** Direct "Sign in with Google" and "Sign in with Facebook" support to fetch tokens easily.
- ⚡ **EAT → Access Converter:** Paste your EAT token or URL, and get your Access Token instantly.
- 📋 **Smart Copy:** One-click copy system with visual feedback (Toast notifications and button state changes).
- 🛡️ **Proxy Backend:** Backend acts as a bridge to the external API, preventing CORS errors.
- 📱 **Mobile First:** Perfectly optimized for both desktop and mobile devices.

---

## 📂 Folder Structure

Ensure your project directory looks exactly like this before running:

```text
FF-Token-Studio/
│
├── app.py                # Main Flask Backend Server
├── requirements.txt      # Python dependencies list
├── README.md             # Project documentation
│
└── static/               # Static files directory
    └── index.html        # Complete Frontend UI (HTML/CSS/JS)