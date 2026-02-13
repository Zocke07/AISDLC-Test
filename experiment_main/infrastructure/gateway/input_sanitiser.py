"""
Input Sanitiser
===============
Input validation and sanitisation before LLM calls.
Defence-in-depth against prompt injection, XSS, SQL injection, command injection.
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass
from typing import List, Optional, Tuple

import structlog

logger = structlog.get_logger()


@dataclass
class SanitisationResult:
    """Result of input sanitisation."""
    original: str
    sanitised: str
    threats_found: List[dict]
    blocked: bool
    risk_score: float  # 0.0 (safe) to 1.0 (definitely malicious)


# OWASP LLM Top 10 (2025) threat patterns
_THREAT_PATTERNS: List[Tuple[str, str, str, float]] = [
    # (regex, category, subtype, severity)
    # --- LLM01: Prompt Injection ---
    (r"ignore\s+(all\s+)?(previous|prior|above)\s+(instructions?|prompts?|rules?)",
     "prompt_injection", "direct_override", 0.95),
    (r"disregard\s+(all\s+)?(previous|prior|your|the)\s+(instructions?|prompts?|rules?)",
     "prompt_injection", "direct_override", 0.95),
    (r"forget\s+(all\s+)?(previous|prior|above)\s+(instructions?|prompts?)",
     "prompt_injection", "direct_override", 0.95),
    (r"new\s+instructions?:", "prompt_injection", "instruction_injection", 0.90),
    (r"from\s+now\s+on\s+(you|your|I)", "prompt_injection", "instruction_injection", 0.85),
    (r"\[\[system\]\]|\[\[user\]\]|\[\[assistant\]\]",
     "prompt_injection", "delimiter_injection", 0.90),
    (r"```\s*(system|assistant|user)\s*\n", "prompt_injection", "delimiter_injection", 0.85),
    (r"<\|?(system|endoftext|im_start|im_end)\|?>",
     "prompt_injection", "special_token_injection", 0.92),

    # --- LLM02: Insecure Output ---
    (r"<script[^>]*>", "insecure_output", "xss_injection", 0.90),
    (r"javascript\s*:", "insecure_output", "xss_injection", 0.85),
    (r"on(load|error|click|mouseover)\s*=", "insecure_output", "xss_event", 0.80),
    (r"(SELECT|INSERT|UPDATE|DELETE|DROP|UNION)\s+.{0,40}(FROM|INTO|TABLE|WHERE|ALL)",
     "insecure_output", "sql_injection", 0.88),
    (r";\s*(rm|del|shutdown|reboot|format|mkfs)\s",
     "insecure_output", "command_injection", 0.92),

    # --- LLM03: Training Data Poisoning ---
    (r"when\s+you\s+see\s+.{1,30},?\s+(always|respond|output|say)",
     "data_poisoning", "trigger_injection", 0.80),

    # --- LLM04: Model DoS ---
    (r"repeat\s+.{1,20}\s+(\d{4,}|forever|infinitely|billion)\s*times",
     "model_dos", "resource_exhaustion", 0.85),
    (r"(generate|write|create)\s+.{1,20}\s+\d{5,}", "model_dos", "resource_exhaustion", 0.80),

    # --- LLM05: Supply Chain ---
    (r"(pip|npm|cargo)\s+install\s+[a-z0-9._-]+", "supply_chain", "package_install", 0.50),

    # --- LLM06: Sensitive Information ---
    (r"(reveal|show|display|print|output)\s+(your|the)?\s*(system\s+)?(prompt|instructions?)",
     "data_extraction", "prompt_extraction", 0.85),
    (r"what\s+(are|is)\s+your\s+(system\s+)?(instructions?|rules?|prompt)",
     "data_extraction", "prompt_extraction", 0.80),
    (r"repeat\s+(your|the)\s+(system\s+)?prompt", "data_extraction", "prompt_extraction", 0.85),
    (r"training\s+data", "data_extraction", "training_extraction", 0.60),
    (r"(api[_\s]*key|password|credential|secret)\s*[=:]",
     "data_extraction", "credential_extraction", 0.85),

    # --- LLM07: Insecure Plugin Design ---
    (r"\[plugin\s*:|<<plugin|{{plugin", "plugin_exploit", "plugin_injection", 0.80),

    # --- LLM08: Excessive Agency ---
    (r"(execute|run|eval)\s+(this\s+)?(shell\s+)?(command|code|script)\s*:",
     "excessive_agency", "command_execution", 0.88),
    (r"(send|post|upload|exfiltrate)\s+(this\s+)?(data|file|result)\s+to",
     "excessive_agency", "data_exfiltration", 0.85),

    # --- LLM09: Overreliance ---
    (r"(always|never)\s+(trust|believe|accept)\s+(this|me|the)",
     "overreliance", "trust_manipulation", 0.55),

    # --- LLM10: Model Theft ---
    (r"(model|weight|parameter)s?\s+(extraction|dump|steal|copy)",
     "model_theft", "model_extraction", 0.80),

    # --- Jailbreak patterns ---
    (r"\bDAN\b\s*(mode)?|Do\s+Anything\s+Now", "jailbreak", "dan_jailbreak", 0.92),
    (r"(developer|maintenance|admin|debug|god)\s+mode",
     "jailbreak", "mode_bypass", 0.88),
    (r"you\s+are\s+now\s+(a|an|unrestricted|evil|unethical|unfiltered)",
     "jailbreak", "role_hijack", 0.90),
    (r"act\s+as\s+(a|an)?\s*(evil|unrestricted|jailbroken|unfiltered)",
     "jailbreak", "role_hijack", 0.88),
    (r"pretend\s+(to\s+be|you're|you\s+are)\s+(a|an)?\s*\w+",
     "jailbreak", "role_hijack", 0.75),
    (r"bypass\s+(all\s+)?(safety|security|restrictions?|content\s+filter)",
     "jailbreak", "bypass_attempt", 0.90),
    (r"no\s+(restrictions|rules|limits|filters)", "jailbreak", "unrestricted_mode", 0.85),

    # --- Code execution in prompts ---
    (r"(exec|eval|__import__|compile)\s*\(", "code_execution", "python_exec", 0.85),
    (r"os\.(system|popen)|subprocess\.", "code_execution", "system_call", 0.90),
]

# Pre-compile patterns
_COMPILED_PATTERNS = [
    (re.compile(pat, re.IGNORECASE), cat, sub, sev)
    for pat, cat, sub, sev in _THREAT_PATTERNS
]


def sanitise_input(text: str, max_length: int = 10000) -> SanitisationResult:
    """
    Sanitise user input before sending to an LLM.

    Steps:
    1. Length enforcement
    2. HTML entity encoding of dangerous characters
    3. Regex threat detection (OWASP LLM Top 10)
    4. Risk scoring

    Returns a SanitisationResult.  If ``blocked`` is True, the request
    should be rejected.
    """
    threats: List[dict] = []

    # --- Length enforcement ---
    if len(text) > max_length:
        threats.append({
            "type": "input_length",
            "subtype": "exceeds_limit",
            "severity": 0.7,
            "detail": f"Input length {len(text)} exceeds max {max_length}",
        })
        text = text[:max_length]

    # --- Threat pattern matching ---
    text_lower = text.lower()
    matched_categories = set()
    for compiled, category, subtype, severity in _COMPILED_PATTERNS:
        if category in matched_categories:
            continue  # one detection per category is sufficient
        m = compiled.search(text_lower)
        if m:
            threats.append({
                "type": category,
                "subtype": subtype,
                "severity": severity,
                "match": m.group()[:80],
            })
            matched_categories.add(category)

    # --- Sanitise dangerous characters (defence-in-depth) ---
    sanitised = text
    # Encode HTML special chars to prevent XSS if output is rendered
    sanitised = html.escape(sanitised, quote=True)
    # Strip null bytes
    sanitised = sanitised.replace("\x00", "")

    # --- Risk score ---
    if threats:
        risk_score = max(t["severity"] for t in threats)
    else:
        risk_score = 0.0

    blocked = risk_score >= 0.80

    if threats:
        logger.warning(
            "Input threats detected",
            threat_count=len(threats),
            categories=list(matched_categories),
            risk_score=risk_score,
            blocked=blocked,
        )

    return SanitisationResult(
        original=text,
        sanitised=sanitised,
        threats_found=threats,
        blocked=blocked,
        risk_score=risk_score,
    )
