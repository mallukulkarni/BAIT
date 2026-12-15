"""
Tests for the analysis engine (message and URL analysis).
"""
import pytest
from app.services.analysis_engine import analyze_message, analyze_url


def test_message_high_risk_otp_urgency():
    text = "Your SBI account will be suspended. Share OTP 482910 with our agent immediately to verify."
    result = analyze_message(text)
    assert result["risk_level"] == "high"
    assert result["score"] > 50
    assert len(result["indicators"]) > 0


def test_message_high_risk_prize_payment():
    text = "Congratulations! You won ₹10 Lakh lottery. Pay ₹2000 processing fee to claim your prize now."
    result = analyze_message(text)
    assert result["risk_level"] in ("suspicious", "high")
    assert len(result["indicators"]) >= 2


def test_message_low_risk_normal():
    text = "Hi, can we meet for lunch tomorrow at 1 PM?"
    result = analyze_message(text)
    assert result["risk_level"] == "low"
    assert result["score"] <= 25


def test_message_impersonation_detected():
    text = "This is RBI. Your account is blocked. Click here to verify your details."
    result = analyze_message(text)
    labels = [i["label"] for i in result["indicators"]]
    assert any("impersonation" in l.lower() or "trusted organization" in l.lower() for l in labels)


def test_message_has_disclaimer():
    result = analyze_message("Hello world")
    assert "disclaimer" in result
    assert len(result["disclaimer"]) > 10


def test_message_has_recommended_actions():
    result = analyze_message("Send your OTP urgently")
    assert "recommended_actions" in result
    assert isinstance(result["recommended_actions"], list)
    assert len(result["recommended_actions"]) > 0


def test_url_ip_address_high_risk():
    result = analyze_url("http://192.168.1.1/sbi/verify")
    assert result["risk_level"] in ("suspicious", "high")
    labels = [i["label"] for i in result["indicators"]]
    assert any("IP address" in l for l in labels)


def test_url_suspicious_tld():
    result = analyze_url("http://hdfc-banking.xyz/login")
    assert result["risk_level"] in ("suspicious", "high")


def test_url_brand_in_path():
    result = analyze_url("http://secure-verify.com/sbi/login")
    assert result["risk_level"] in ("suspicious", "high")


def test_url_low_risk_google():
    result = analyze_url("https://www.google.com/search?q=cybersecurity")
    assert result["risk_level"] == "low"
    assert result["score"] <= 25


def test_url_http_banking():
    result = analyze_url("http://my-bank-login.com/secure/verify")
    assert result["risk_level"] in ("suspicious", "high")


def test_url_never_makes_request():
    """Ensure analyze_url does not make HTTP requests (offline test)."""
    import socket
    original = socket.socket.connect

    def no_connect(*args, **kwargs):
        raise AssertionError("analyze_url should never make network connections!")

    socket.socket.connect = no_connect
    try:
        analyze_url("http://example.com")
    finally:
        socket.socket.connect = original
