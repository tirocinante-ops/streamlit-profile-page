# Streamlit Profile Page

Build a personal profile page using [Streamlit](https://streamlit.io/). This project walks you through creating a clean, interactive, and deployable personal portfolio/profile app entirely in Python — no frontend experience required.

## 📺 Course

This project accompanies the course: https://youtu.be/VqgUkExPvLY?si=IeJmKbJtiuZm4GkQ

## 🚀 Features

- **Hero section** with name, headline, and profile photo
- **About me** bio section
- **Skills** showcase with progress bars or badges
- **Projects** gallery with descriptions and links
- **Contact** section with social links and email
- **Sidebar navigation** for multi-section layout
- **Responsive design** that works on desktop and mobile
- **One-command deployment** to Streamlit Community Cloud

## 🛠️ Tech Stack

- [Python 3.8+](https://www.python.org/)
- [Streamlit](https://streamlit.io/) — app framework
- [Pillow (PIL)](https://python-pillow.org/) — image handling (optional)

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/streamlit-profile-page.git
   cd streamlit-profile-page
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Running the App

```bash
streamlit run app.py
```

Then open the URL shown in your terminal (typically `http://localhost:8501`).

## 📁 Project Structure

```
streamlit-profile-page/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── assets/             # Images, icons, and static files
│   └── profile.jpg     # Your profile photo
└── pages/              # Additional multi-page sections (optional)
    ├── about.py
    ├── projects.py
    └── contact.py
```

## 🎨 Customization

Edit `app.py` to personalize your profile:

- Update your name, headline, and bio
- Replace `assets/profile.jpg` with your own photo
- Add your skills, projects, and social links
- Adjust colors and layout using Streamlit's theming options

## ☁️ Deployment

Deploy for free on [Streamlit Community Cloud](https://streamlit.io/cloud):

1. Push this repo to GitHub
2. Connect your GitHub account to Streamlit Cloud
3. Select this repository and branch
4. Set the main file path to `app.py`
5. Click **Deploy**

Your app will be live at a `your-app.streamlit.app` URL.

My app will be live at: https://app-profile-page-gdztzamwkb7xstzinbcvzo.streamlit.app/

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙌 Acknowledgments

Built following the Streamlit profile page course: https://youtu.be/VqgUkExPvLY?si=IeJmKbJtiuZm4GkQ

---

Made with ❤️ and [Streamlit](https://streamlit.io/)