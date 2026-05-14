from src.ocr_reader import is_allowed_file


def test_is_allowed_file():
    assert is_allowed_file("report.pdf")
    assert is_allowed_file("image.png")
    assert is_allowed_file("photo.JPG")
    assert not is_allowed_file("document.docx")
