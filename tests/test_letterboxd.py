"""
Tests for the letterboxd module
"""
import io
import json
import pytest

import pandas as pd

from moviedata.sources.letterboxd import letterboxd
from moviedata.core import tools

def test_letterboxd_init():
    """
    Test if init function works and assigs base parameters.
    """
    lb = letterboxd()
    assert lb.base_url is not None
    assert lb.timeout is not None

def test_letterboxd_get_headers():
    """
    Test if HTTP headers can be obtained.
    """
    lb = letterboxd()
    lb.get_headers()

    # Assertions check values instead of manual visual checks
    assert lb.headers is not None
    assert isinstance(lb.headers, tuple)

def test_letterboxd_get_userdata():
    """
    Test if userdata can be obtained correctly.
    """
    lb = letterboxd()
    lb.get_userdata()

    # Basic assertions check values instead of manual visual checks
    assert lb.userdata is not None
    assert isinstance(lb.userdata, io.BytesIO)
    assert lb.headers is not None
    assert isinstance(lb.headers, tuple)

    # Get letterbox import configurations from config file
    letterboxd_config_filepath = "src/moviedata/services/configs/letterboxd_config.json"
    with open(letterboxd_config_filepath, "rb") as f:
        letterboxd_config = json.load(f)

    # Open downloaded userdata and ensure that each required
    # CSV file is available and imported correctly
    for table, config in letterboxd_config.items():
        print(f"[INFO] Processing table {table}...")
        file = None
        file = tools.extract_file_from_zip_io(lb.userdata, config['filepath'])
        assert file is not None

        df = pd.read_csv(file, skiprows=config['skiprows'])
        assert df.shape[0] > 0
        print(f"[INFO] Successfully imported {df.shape[0]} entries!")

