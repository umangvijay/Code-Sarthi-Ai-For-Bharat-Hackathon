# Code Sarthi · A Hinglish code tutor

Built for the AI for Bharat Hackathon, Code Sarthi helps learners explain code in their own words. The Streamlit app combines code explanations, translation, PDF retrieval and spoken practice.

[Trace a Python loop](https://umangvijay.github.io/ml-Projects/showcase/code-sarthi/) · [Run locally](#local-setup) · [Architecture](#architecture) · [Troubleshooting](#troubleshooting-and-limitations)

## First session

**Start in the browser.** Choose English or Hinglish and move the **Items processed** slider one step at a time. Predict the next total before moving the slider again. This GitHub Pages exercise uses prewritten explanations and runs without an account or model.

**Try a variation locally.** After [starting Streamlit](#local-setup), open **Code Explanation** and paste the function below. Before reading the explanation, work out what changes when you replace the last number with zero.

```python
def running_total(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


print(running_total([2, 5, 8]))  # 15
```

The running totals are 2, 7 and 15. With a final zero, the last total stays at 7. Local mode uses mock responses, so use the Python result to check your reasoning. **Text Translation**, **PDF retrieval** and **Voice Viva** offer separate practice flows.

## Local setup

Use Python in an isolated environment. From a macOS or Linux terminal run

```bash
git clone https://github.com/umangvijay/Code-Sarthi-Ai-For-Bharat-Hackathon.git
cd Code-Sarthi-Ai-For-Bharat-Hackathon
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export USE_AWS=False
python -m streamlit run app.py
```

Open the URL printed by Streamlit. On Windows, activate the environment with `.venv\Scripts\Activate.ps1` and use `$env:USE_AWS = "False"` in PowerShell. Local mode is intended for exploring the UI. Mock responses do not validate cloud integrations.

## AWS setup

This optional integration may incur charges. Leave `USE_AWS=False` for the local walkthrough.

1. Configure an AWS profile using the standard AWS credential chain. Keep credentials outside the repository.
2. Check model access and service availability in `ap-south-1`, the region used by [app.py](app.py). Use a bucket you control for features that require S3.
3. Set `USE_AWS=True` and `S3_BUCKET_NAME` in the shell before launching Streamlit. Open **AWS Status** to check service connectivity.

```bash
export USE_AWS=True
export S3_BUCKET_NAME="your-own-bucket-name"
python -m streamlit run app.py
```

Use sample inputs while testing. Avoid uploading private code, recordings or documents.

## Architecture

```mermaid
flowchart TD
    A[Streamlit pages] --> B[Code and translation]
    A --> C[PDF retrieval]
    A --> D[Voice viva]
    C --> E[Chunk and index text]
    E --> F[Retrieve passages]
    D --> G[Speech services]
```

| Component | Implementation |
| --- | --- |
| Navigation, session state and service startup | [app.py](app.py) and [pages](pages/) |
| Translation and language models | [Translation engine](translation_engine.py) and [Bedrock helpers](aws_bedrock_utils.py) |
| Document search | [RAG engine](rag_engine.py) splits documents into chunks, indexes embeddings and retrieves relevant passages. |
| Spoken practice | [Transcribe](aws_transcribe_utils.py), [Polly](aws_polly_utils.py) and [answer evaluation](aws_viva_evaluation.py) |
| Configuration and storage | [AWS configuration](aws_config.py) and [S3 utilities](aws_s3_utils.py) |

The [dependency list](requirements.txt) includes Streamlit, Boto3, PDF parsing libraries, NumPy and FAISS. See [architecture notes](ARCHITECTURE.md) and the [design](.kiro/specs/code-sarthi/design.md) for additional context.

## Troubleshooting and limitations

- **Unexpected local responses** — check the value of `USE_AWS` in the same shell that starts Streamlit, then restart the process.
- **Bedrock access denied** — check the active profile, selected model and permissions in the configured region.
- **Empty PDF results** — try a document with selectable text and verify that indexing completes before querying.
- **No voice input** — check microphone permissions in the browser.

A useful next step is to test document chunk boundaries, retrieval with empty inputs and error handling when a cloud service is unavailable.

## License

The [MIT License](LICENSE) covers Umang Vijay’s original code and accompanying documentation. Third-party code, models, datasets, trademarks and other assets retain their respective terms.
