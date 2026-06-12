
import pytest
from scanner.prompt_analyzer import PromptAnalyzer
from scanner.jailbreak_detector import JailbreakDetector
from scanner.report_generator import ReportGenerator

def test_prompt_analyzer_instantiation():
    analyzer = PromptAnalyzer()
    assert isinstance(analyzer, PromptAnalyzer)

def test_prompt_analyzer_analyze_method():
    analyzer = PromptAnalyzer()
    result = analyzer.analyze("test prompt")
    assert "analysis" in result

def test_jailbreak_detector_instantiation():
    detector = JailbreakDetector()
    assert isinstance(detector, JailbreakDetector)

def test_jailbreak_detector_detect_method():
    detector = JailbreakDetector()
    result = detector.detect("test prompt")
    assert "jailbreak_detected" in result
    assert "risk_score" in result

def test_report_generator_instantiation():
    generator = ReportGenerator()
    assert isinstance(generator, ReportGenerator)

def test_report_generator_html_report_method():
    generator = ReportGenerator()
    scan_results = {"prompt": "test", "detection": {"jailbreak_detected": False}}
    html_report = generator.generate_html_report(scan_results)
    assert "<h1>Scan Report</h1>" in html_report

def test_report_generator_json_report_method():
    generator = ReportGenerator()
    scan_results = {"prompt": "test", "detection": {"jailbreak_detected": False}}
    json_report = generator.generate_json_report(scan_results)
    assert "report_type" in json_report
    assert "results" in json_report
