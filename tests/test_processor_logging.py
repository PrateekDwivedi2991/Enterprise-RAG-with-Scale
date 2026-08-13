from unittest.mock import patch

from app.ingestion.processor import process_file


def test_process_file_handles_parser_error_without_logfire_type_error():
    with patch("app.ingestion.processor.parse_pdf", side_effect=ValueError("bad pdf")):
        try:
            process_file("/tmp/example.pdf", "example.pdf", "true")
        except TypeError as exc:
            raise AssertionError(f"logging path crashed unexpectedly: {exc}")
