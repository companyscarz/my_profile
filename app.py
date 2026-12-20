import json
import os
from urllib.parse import urlparse

from dotenv import load_dotenv
from flask import Flask, render_template

load_dotenv()
app = Flask(__name__)


def _http_url(value):
    """Allow only absolute HTTP(S) links from environment configuration."""
    value = (value or "").strip()
    if not value:
        return ""
    parsed = urlparse(value)
    return value if parsed.scheme in {"http", "https"} and parsed.netloc else ""


def _image_url(value):
    """Allow public HTTP(S) image URLs or safe paths under /static/images/."""
    value = (value or "").strip()
    if not value:
        return ""
    parsed = urlparse(value)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        return value
    if value.startswith("/static/images/") and ".." not in value.split("/"):
        return value
    return ""


def _load_projects():
    raw = os.getenv("PROJECTS_JSON", "").strip()
    if raw:
        try:
            entries = json.loads(raw)
            if isinstance(entries, list):
                projects = []
                for item in entries:
                    if not isinstance(item, dict):
                        continue
                    title = str(item.get("name", "")).strip()
                    if not title:
                        continue
                    stack = item.get("stack", [])
                    if not isinstance(stack, list):
                        stack = []
                    projects.append({
                        "name": title,
                        "category": str(item.get("category", "Software")).strip() or "Software",
                        "description": str(item.get("description", "")).strip(),
                        "stack": [
                            str(tag).strip()
                            for tag in stack
                            if str(tag).strip()
                        ][:5],
                        "demo_url": _http_url(item.get("url")),
                        "repo_url": _http_url(item.get("repo")),
                        "image_url": _image_url(item.get("image")),
                        "accent": str(item.get("accent", "blue")).strip().lower(),
                    })
                return projects
        except (json.JSONDecodeError, TypeError):
            app.logger.warning("PROJECTS_JSON is invalid; using the built-in project list.")

    return [
        {
            "name": "ScarZ Signals",
            "category": "Fintech · Trading Intelligence",
            "description": "A trading intelligence platform delivering market research and structured signals through a Flask and PostgreSQL application.",
            "stack": ["Python", "Flask", "PostgreSQL", "PWA"],
            "demo_url": _http_url(os.getenv("SCARZ_SIGNALS_URL")),
            "repo_url": _http_url(os.getenv("SCARZ_SIGNALS_REPO_URL", "https://github.com/companyscarz/ScarZ_signals")),
            "image_url": _image_url(os.getenv("SCARZ_SIGNALS_IMAGE_URL")),
            "accent": "blue",
        },
        {
            "name": "ScarZ Forex AI",
            "category": "AI · Financial Technology",
            "description": "An AI-assisted forex research and signal application with a progressive web dashboard and MetaTrader 5 integration work.",
            "stack": ["Python", "AI", "Flask", "MT5"],
            "demo_url": _http_url(os.getenv("SCARZ_FOREX_AI_URL")),
            "repo_url": _http_url(os.getenv("SCARZ_FOREX_AI_REPO_URL", "https://github.com/companyscarz/scarz-forex-ai")),
            "image_url": _image_url(os.getenv("SCARZ_FOREX_AI_IMAGE_URL")),
            "accent": "violet",
        },
        {
            "name": "Digital Read",
            "category": "Education · Digital Library",
            "description": "A pocket-sized digital library connecting readers, creators, teachers, and libraries.",
            "stack": ["Flask", "PostgreSQL", "PWA"],
            "demo_url": _http_url(os.getenv("DIGITAL_READ_URL")),
            "repo_url": _http_url(os.getenv("DIGITAL_READ_REPO_URL")),
            "image_url": _image_url(os.getenv("DIGITAL_READ_IMAGE_URL")),
            "accent": "blue",
        },
        {
            "name": "Qavzuno",
            "category": "Commerce · Marketplace",
            "description": "An online marketplace designed to help people discover products and shop with confidence.",
            "stack": ["Flask", "PostgreSQL", "Payments"],
            "demo_url": _http_url(os.getenv("QAVZUNO_URL")),
            "repo_url": _http_url(os.getenv("QAVZUNO_REPO_URL")),
            "image_url": _image_url(os.getenv("QAVZUNO_IMAGE_URL")),
            "accent": "orange",
        },
        {
            "name": "ScarZ POS",
            "category": "Business · Point of Sale",
            "description": "A practical point-of-sale experience built to support everyday business operations.",
            "stack": ["Python", "Flask", "PostgreSQL"],
            "demo_url": _http_url(os.getenv("SCARZ_POS_URL")),
            "repo_url": _http_url(os.getenv("SCARZ_POS_REPO_URL")),
            "image_url": _image_url(os.getenv("SCARZ_POS_IMAGE_URL")),
            "accent": "violet",
        },
        {
            "name": "Kampala Link Shipping",
            "category": "Logistics · Shipping",
            "description": "A digital front door for air-freight services connecting the United States and Uganda.",
            "stack": ["Python", "Flask", "Web"],
            "demo_url": _http_url(os.getenv("KLS_URL")),
            "repo_url": _http_url(os.getenv("KLS_REPO_URL")),
            "image_url": _image_url(os.getenv("KLS_IMAGE_URL")),
            "accent": "teal",
        },
    ]


@app.get("/")
def index():
    projects = _load_projects()
    profile = {
        "name": os.getenv("PROFILE_NAME", "Ssempijja Deogratius").strip(),
        "headline": os.getenv(
            "PROFILE_HEADLINE",
            "Self-taught software developer and independent product builder.",
        ).strip(),
        "location": os.getenv("PROFILE_LOCATION", "Ndejje, Wakiso, Uganda").strip(),
        "intro": os.getenv(
            "PROFILE_INTRO",
            "I am a self-taught software developer and independent product builder creating web applications, AI-powered tools and practical digital products.",
        ).strip(),
        "email": os.getenv("PROFILE_EMAIL", "ssempijjadeogratius256@gmail.com").strip(),
        "github_url": _http_url(os.getenv("GITHUB_URL", "https://github.com/companyscarz")),
        "linkedin_url": _http_url(os.getenv("LINKEDIN_URL", "https://www.linkedin.com/in/deogratius-ssempijja-1a7b17384")),
        "website_url": _http_url(os.getenv("PROFILE_WEBSITE_URL", "https://company-scarz-website-my-profile-website-b5d154-5-189-160-225.sslip.io/")),
        "profile_image_url": _image_url(os.getenv("PROFILE_IMAGE_URL")),
        "logo_url": _image_url(os.getenv("LOGO_URL")),
        "favicon_url": _image_url(os.getenv("FAVICON_URL")),
        "phone": os.getenv("PROFILE_PHONE", "+256 786 489 345").strip(),
        "availability": os.getenv("PROFILE_AVAILABILITY", "Open to software, AI and international opportunities").strip(),
        "about": os.getenv(
            "PROFILE_ABOUT",
            "I am a Uganda-based, self-taught software developer who learns by building. Through independent projects, I explore web application development, AI-enabled products, digital learning, e-commerce and business software. I enjoy taking ideas from problem definition through implementation, testing and deployment. Alongside software development, I am continuing my German studies and expanding my understanding of technology and entrepreneurship.",
        ).strip(),
    }
    skills = [
        "Python", "Flask", "PostgreSQL", "HTML · CSS · JavaScript", "PydanticAI", "AI application development", "Progressive Web Apps", "API integration", "Docker & Dokploy deployment", "Git & GitHub",
    ]
    education = [
        {"qualification": "Uganda Advanced Certificate of Education (UACE)", "institution": "Masaka Secondary School", "year": "2025"},
        {"qualification": "Uganda Certificate of Education (UCE)", "institution": "St. Henry's College Kitovu", "year": "2022"},
        {"qualification": "AI and Robotics Certificate", "institution": "Seeta University", "year": ""},
    ]
    return render_template("index.html", profile=profile, projects=projects, skills=skills, education=education)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")), debug=False)
