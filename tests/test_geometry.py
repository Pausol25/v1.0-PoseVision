import pytest

from src.vision.geometry.angles import GeometryUtils


def test_angle_between_perpendicular_segments() -> None:
    assert GeometryUtils.angle_between((1, 0), (0, 0), (0, 1)) == pytest.approx(90)


def test_angle_between_rejects_coincident_points() -> None:
    with pytest.raises(ValueError, match="coincident points"):
        GeometryUtils.angle_between((0, 0), (0, 0), (0, 1))


def test_distance_between_points() -> None:
    assert GeometryUtils.distance((0, 0), (3, 4)) == pytest.approx(5)
