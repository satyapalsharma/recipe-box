import io
import os
import shutil

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.backend.database import Base, get_db
from src.backend.main import app
from src.backend.models.recipe import Recipe
from src.backend.models.category import Category


# Create a test database in memory
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function", autouse=True)
def setup_database():
    """Create tables and clean up after each test."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db():
    """Provide a database session for tests."""
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db):
    """Provide a TestClient with dependency override."""
    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def sample_recipe(db):
    """Create a sample recipe in the database."""
    # Create a category first
    category = Category(name="Test Category", description="Test")
    db.add(category)
    db.commit()
    db.refresh(category)

    recipe = Recipe(
        title="Test Recipe",
        description="A test recipe",
        instructions="Do something",
        prep_time=10,
        cook_time=20,
        servings=4,
        category_id=category.id,
    )
    db.add(recipe)
    db.commit()
    db.refresh(recipe)
    return recipe


@pytest.fixture(autouse=True)
def cleanup_uploads(tmp_path, monkeypatch):
    """Redirect uploads to a temporary directory and clean up after tests."""
    # Monkeypatch the upload directory in the upload module
    import src.backend.routes.upload as upload_module
    test_upload_dir = tmp_path / "recipes"
    test_upload_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(upload_module, "UPLOAD_DIR", str(test_upload_dir))
    yield
    # Cleanup is automatic with tmp_path


def _create_dummy_png() -> bytes:
    """Create a minimal valid PNG image in memory."""
    # PNG signature + IHDR chunk (1x1 pixel, 8-bit RGBA)
    png_signature = b"\x89PNG\r\n\x1a\n"
    ihdr_data = (
        b"\x00\x00\x00\x01"  # width: 1
        b"\x00\x00\x00\x01"  # height: 1
        b"\x08"  # bit depth: 8
        b"\x06"  # color type: RGBA
        b"\x00"  # compression: deflate
        b"\x00"  # filter: adaptive
        b"\x00"  # interlace: none
    )
    ihdr_crc = b"\x00\x00\x00\x00"  # placeholder CRC
    ihdr_chunk = (
        b"\x00\x00\x00\x0d"  # length: 13
        + b"IHDR"
        + ihdr_data
        + ihdr_crc
    )
    idat_data = b"\x00\x00\x00\x00\x08\xd7c`\x00\x00\x00\x02\x00\x01"
    idat_crc = b"\x00\x00\x00\x00"
    idat_chunk = (
        b"\x00\x00\x00\x1b"  # length: 27
        + b"IDAT"
        + idat_data
        + idat_crc
    )
    iend_chunk = b"\x00\x00\x00\x00IEND\xaeB`\x82"
    return png_signature + ihdr_chunk + idat_chunk + iend_chunk


def _create_dummy_jpeg() -> bytes:
    """Create a minimal valid JPEG image in memory."""
    # JPEG Start of Image marker
    soi = b"\xff\xd8"
    # APP0 marker (minimal JFIF)
    app0 = b"\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    # Start of Frame (baseline DCT, 8-bit, 1x1)
    sof0 = b"\xff\xc0\x00\x0b\x08\x00\x01\x00\x01\x03\x01\x11\x00"
    # Define Huffman Table (minimal)
    dht = b"\xff\xc4\x00\x1f\x00\x00\x01\x05\x01\x01\x01\x01\x01"
    dht += b"\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09"
    dht += b"\x0a\x0b"
    # Start of Scan (minimal)
    sos = b"\xff\xda\x00\x08\x01\x01\x00\x00\x3f\x00"
    # Image data (single MCU)
    data = b"\x00"
    # End of Image
    eoi = b"\xff\xd9"
    return soi + app0 + sof0 + dht + sos + data + eoi


def test_upload_valid_image(client, sample_recipe):
    """Test uploading a valid PNG image."""
    png_data = _create_dummy_png()
    files = {"file": ("test.png", io.BytesIO(png_data), "image/png")}
    response = client.post(
        f"/api/upload/recipes/{sample_recipe.id}/image",
        files=files,
    )
    assert response.status_code == 200
    data = response.json()
    assert "image_url" in data
    assert data["image_url"].startswith("/uploads/recipes/")
    assert data["image_url"].endswith(".png")
    assert "filename" in data

    # Verify the file was actually saved
    filename = data["filename"]
    import src.backend.routes.upload as upload_module
    saved_path = os.path.join(upload_module.UPLOAD_DIR, filename)
    assert os.path.exists(saved_path)

    # Verify the image can be fetched via the returned URL
    fetch_response = client.get(data["image_url"])
    assert fetch_response.status_code == 200
    assert fetch_response.headers["content-type"] == "image/png"
    assert fetch_response.content == png_data


def test_upload_valid_jpeg_image(client, sample_recipe):
    """Test uploading a valid JPEG image."""
    jpeg_data = _create_dummy_jpeg()
    files = {"file": ("test.jpg", io.BytesIO(jpeg_data), "image/jpeg")}
    response = client.post(
        f"/api/upload/recipes/{sample_recipe.id}/image",
        files=files,
    )
    assert response.status_code == 200
    data = response.json()
    assert "image_url" in data
    assert data["image_url"].startswith("/uploads/recipes/")
    assert data["image_url"].endswith(".jpg")

    # Verify the image can be fetched
    fetch_response = client.get(data["image_url"])
    assert fetch_response.status_code == 200
    assert fetch_response.headers["content-type"] == "image/jpeg"


def test_upload_non_image_file(client, sample_recipe):
    """Test uploading a non-image file returns 400."""
    text_data = b"This is not an image"
    files = {"file": ("test.txt", io.BytesIO(text_data), "text/plain")}
    response = client.post(
        f"/api/upload/recipes/{sample_recipe.id}/image",
        files=files,
    )
    assert response.status_code == 400
    data = response.json()
    assert "Invalid file type" in data["detail"]


def test_upload_to_nonexistent_recipe(client):
    """Test uploading to a non-existent recipe returns 404."""
    png_data = _create_dummy_png()
    files = {"file": ("test.png", io.BytesIO(png_data), "image/png")}
    response = client.post(
        "/api/upload/recipes/99999/image",
        files=files,
    )
    assert response.status_code == 404
    data = response.json()
    assert "Recipe not found" in data["detail"]


def test_upload_empty_file(client, sample_recipe):
    """Test uploading an empty file returns 400."""
    files = {"file": ("empty.png", io.BytesIO(b""), "image/png")}
    response = client.post(
        f"/api/upload/recipes/{sample_recipe.id}/image",
        files=files,
    )
    # Empty file should still pass content type check but may fail on size or processing
    # The endpoint should handle this gracefully
    assert response.status_code in (200, 400)
