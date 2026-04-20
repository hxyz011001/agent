# LongCat Client

Simple Python client for LongCat's OpenAI-compatible chat endpoint.

## Requirements

- Python 3.9+
- `LONGCAT_API_KEY` environment variable

## Quick Start

```powershell
$env:LONGCAT_API_KEY="your_key"
python -m longcat_app "Hello"
```

Or use the compatibility script:

```powershell
python one_click_longcat.py "Hello"
```

## Install (optional)

```powershell
pip install -e .
longcat-chat "Hello"
```

## Project Structure

```text
longcat_app/
  client.py      # API request logic
  cli.py         # command-line entry
tests/
one_click_longcat.py  # compatibility entry script
longcat_client.py     # compatibility import path
```

## Run Tests

```powershell
pip install -e .[dev]
pytest
```
