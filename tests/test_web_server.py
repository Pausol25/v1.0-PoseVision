from src.web.server import MAX_IMAGE_BYTES, PoseVisionHandler, create_server


def test_server_binds_to_requested_port() -> None:
    server = create_server("127.0.0.1", 0)
    try:
        assert server.server_address[1] > 0
        assert server.RequestHandlerClass is PoseVisionHandler
    finally:
        server.server_close()


def test_image_limit_is_reasonable() -> None:
    assert MAX_IMAGE_BYTES == 8 * 1024 * 1024
