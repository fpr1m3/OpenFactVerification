# Agent Instructions

This document provides instructions for setting up and working with this project.

## 1. Project Setup

This project uses `poetry` for dependency management.

### 1.1. Installing Dependencies

To install the project dependencies, run the following command:

```bash
poetry install
```

### 1.2. Adding New Dependencies

To add a new dependency, use the `poetry add` command:

```bash
poetry add <package_name>
```

This will add the dependency to the `pyproject.toml` file and install it.

### 1.3. Running Scripts

To run a python script within the poetry environment, use the `poetry run` command:

```bash
poetry run python <path/to/script.py>
```

## 2. NLTK Data

The project uses the `nltk` library, which requires some data to be downloaded.

To download the required `punkt` resource, run the following python code:

```python
import nltk
nltk.download('punkt')
```

You can do this by creating a temporary python script and running it with `poetry run`.

## 3. API Keys

The project requires API keys for various services. These keys should be set as environment variables.

The required API keys are:
- `GEMINI_API_KEY`: For the Gemini API.
- `SERPER_API_KEY`: For the Serper API (used for evidence retrieval).
- `OPENAI_API_KEY`: For the OpenAI API.
- `ANTHROPIC_API_KEY`: For the Anthropic API.

You can set them in your shell like this:

```bash
export GEMINI_API_KEY='<your_gemini_key>'
export SERPER_API_KEY='<your_serper_key>'
```

## 4. Running Tests

The project includes a test script at `script/minimal_test.py`.

To run the tests, you can use the following command from the root of the project:

```bash
poetry run python script/minimal_test.py
```

### 4.1. Testing Different Models

The test script accepts a `--model_name` argument to specify the model to test. For example, to test with the Gemini model, you can run:

```bash
poetry run python script/minimal_test.py --model_name gemini-pro
```

**Note**: The tests are designed to work with a specific model (`gpt-4o` by default). When running the tests with a different model, they are expected to fail because the output of the model will be different from the expected values in the test data. The purpose of running the tests with a different model is to ensure that the code runs without crashing and that the API calls are being made correctly.
