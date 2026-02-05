import pytest
from lib.utils import sort


class TestPackageSort:
    """Test suite for package sorting logic."""

    @pytest.mark.parametrize("width,height,length,mass,expected", [
        # Bulky by volume (100*100*100=1M cm³)
        (100, 100, 100, 10, "SPECIAL"),
        # Bulky by volume (200*200*200=8M cm³)
        (200, 200, 200, 10, "SPECIAL"),
        # Bulky by dimension (150cm >= threshold)
        (150, 100, 100, 10, "SPECIAL"),
        # Bulky by volume AND heavy
        (100, 100, 100, 25, "REJECTED"),
        # Bulky by volume AND heavy
        (200, 200, 200, 25, "REJECTED"),
        # Neither bulky nor heavy
        (149, 149, 149, 19.9, "STANDARD"),
        # Both bulky (by dimension) AND heavy
        (150, 150, 150, 20, "REJECTED"),
        # Standard package (small and light)
        (50, 50, 50, 5, "STANDARD"),
        # Heavy only
        (50, 50, 50, 20, "SPECIAL"),
        # Edge case: exactly at bulky dimension threshold
        (150, 1, 1, 5, "SPECIAL"),
        # Edge case: just below bulky dimension threshold
        (149.9, 149.9, 149.9, 5, "STANDARD"),
    ])
    def test_sort(self, width, height, length, mass, expected):
        """Test package sorting with various dimension and mass combinations."""
        assert sort(width, height, length, mass) == expected

    @pytest.mark.parametrize("width,height,length,mass", [
        (-1, 100, 100, 10),
        (100, -1, 100, 10),
        (100, 100, -1, 10),
        (100, 100, 100, -1),
    ])
    def test_sort_invalid_input(self, width, height, length, mass):
        """Test that negative values raise ValueError."""
        with pytest.raises(ValueError):
            sort(width, height, length, mass)
