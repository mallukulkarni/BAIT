"""
Shared pytest configuration.
Ensures test databases are cleaned up and the app is importable.
"""
import os
import pytest

# Set test environment before importing app
os.environ.setdefault("DATABASE_URL", "sqlite:///./test_bait_conftest.db")
os.environ.setdefault("SECRET_KEY", "test-secret-key-for-pytest-only-32chars")
