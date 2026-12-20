import json
import sys
from pathlib import Path

# Ensure the repository root is importable when pytest uses an isolated import path.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app, _http_url


def test_homepage_renders_profile_and_projects():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Ssempijja Deogratius" in response.data
    assert b"Digital Read" in response.data
    assert b"Qavzuno" in response.data


def test_health_endpoint():
    app.config["TESTING"] = True
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_http_url_rejects_non_http_schemes():
    assert _http_url("javascript:alert(1)") == ""
    assert _http_url("https://example.com/path") == "https://example.com/path"


def test_projects_json_can_override_default_list(monkeypatch):
    monkeypatch.setenv(
        "PROJECTS_JSON",
        json.dumps([{
            "name": "Configured project",
            "category": "Demo",
            "description": "Loaded from environment",
            "stack": ["Python"],
            "url": "https://example.com",
            "repo": "https://github.com/example/project",
        }]),
    )
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert b"Configured project" in response.data
    assert b"Digital Read" not in response.data

def test_skills_section_and_contact_email_render():
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert b"TOOLS &amp; TECHNOLOGIES" in response.data or b"TOOLS & TECHNOLOGIES" in response.data
    assert b"Python" in response.data
    assert b"ssempijjadeogratius256@gmail.com" in response.data


def test_profile_details_and_education_render():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Ndejje, Wakiso, Uganda" in response.data
    assert b"+256 786 489 345" in response.data
    assert b"deogratius-ssempijja-1a7b17384" in response.data
    assert b"Masaka Secondary School" in response.data
    assert b"St. Henry" in response.data
    assert b"January 2027" in response.data
    assert b"ScarZ Forex AI" in response.data
    assert b"ScarZ Signals" in response.data


def test_project_cover_images_render_from_environment(monkeypatch):
    monkeypatch.setenv("SCARZ_SIGNALS_IMAGE_URL", "/static/images/scarz-signals-cover.webp")
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert b"/static/images/scarz-signals-cover.webp" in response.data
    assert b"ScarZ Signals project cover" in response.data


def test_image_url_rejects_unsafe_local_paths():
    from app import _image_url

    assert _image_url("/static/images/profile-photo.jpg") == "/static/images/profile-photo.jpg"
    assert _image_url("/static/../../secret.txt") == ""
    assert _image_url("javascript:alert(1)") == ""
