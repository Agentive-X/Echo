# Echo

![Echo logo](https://www.agentivex.online/agent-logos/echo.png)

**Marketing Agent by [AgentiveX](https://www.agentivex.online/)**

Echo's product direction is brand-aware campaign and content drafting. This repository currently contains a local synthetic prototype that previews one fixed, generic campaign draft.

## Prototype boundary

- The API returns one fixed synthetic example. The UI has no brand/client data input, free-text, file upload, channel connector, or publishing action.
- The example is not based on a real brand, product, or approved product facts.
- No AI/model, analytics, authentication, persistence, channel-specific adaptation, or external publishing is implemented.
- Review every future claim and obtain channel authorization before publication.

[Meet Echo](https://www.agentivex.online/agents/echo)

## Local development

Requirements: Node.js 22+ and Python 3.11+.

Create a Python virtual environment and install the pinned API/test dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r services\api\requirements.txt
```

Start the API in one terminal:

```powershell
.\.venv\Scripts\python.exe -m uvicorn services.api.app.main:app --reload --host 127.0.0.1 --port 8000
```

Install and start the web app in another terminal:

```powershell
npm ci --prefix apps\web
npm run dev --prefix apps\web
```

Open the local Vite URL printed in the terminal. The API listens only on loopback.

## Checks

```powershell
.\.venv\Scripts\python.exe -m pytest services\api\tests
npm ci --prefix apps\web
npm run build --prefix apps\web
```

## Engineering documentation

- [Product overview](docs/product/overview.md)
- [Architecture](docs/architecture/overview.md)
- [Security baseline](docs/security/baseline.md)
- [Operations readiness](docs/operations/readiness.md)
- [Contributing](CONTRIBUTING.md)
- [Security reporting](SECURITY.md)
