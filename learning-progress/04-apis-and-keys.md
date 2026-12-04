# Lesson 04 - APIs and Keys

Status: Completed
Date: 2026-12-04

## Implementation

- Provider: Google Gemini
- Model: gemini-3.5-flash-lite
- SDK: google-genai 3.7.0
- Python: 3.12.13
- Credential loading: python-dotenv

## API Validation

| Method | Input Tokens | Output Tokens | Result |
|---|---:|---:|---|
| Gemini SDK | 10 | 36 | Success |
| Raw HTTP | 10 | 31 | HTTP 200 |

## Authentication Failure Test

Both SDK and raw HTTP requests returned:

- HTTP status: 400
- Status: INVALID_ARGUMENT
- Reason: API_KEY_INVALID

## Security

- Credentials stored outside the Git repository.
- Credential file permissions: 600.
- No API keys hardcoded in source code.
- Invalid credentials should be tested using temporary
  environment variable overrides.

## Engineering Decisions

- Use Gemini as the primary learning API provider.
- Preserve the original Anthropic implementation.
- Maintain the Gemini implementation in second_api_call.py.
- Understand both SDK abstraction and raw HTTP communication.
- Inspect provider-specific error details.
- Do not automatically retry invalid authentication requests.

## Validation

- Python virtual environment: PASS
- Package compatibility: PASS
- SDK request: PASS
- Raw HTTP request: PASS
- Authentication failure test: PASS
