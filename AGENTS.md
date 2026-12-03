# Travel Agent Planner - AI SDLC & Project Rules

## Zasady współpracy (AI SDLC)
1. **Pracujemy małymi krokami:** Nie generujemy całej aplikacji naraz. Każda sesja to konkretny, realizowalny krok.
2. **Tłumaczenie decyzji:** Wyjaśniamy kluczowe koncepcje przy wprowadzaniu nowych wzorców (zwłaszcza Python, Kubernetes, nowa infrastruktura).
3. **Jakość ponad szybkość:** Od początku dbamy o typowanie, czystą strukturę, lintowanie i testowalność kodu.

## Architektura i Stack Technologiczny
* **Frontend (`frontend/`):** React + TypeScript + Vite + Tailwind CSS.
  * Linter: ESLint + Prettier
  * Testy E2E: Cypress
* **Backend (`backend/`):** Python 3.12+ + FastAPI + Pydantic.
  * **Ważne (SDK):** Używamy **`google-genai`** (nowe, oficjalne SDK REST/HTTP), a NIE `google-generativeai` (starsze, problematyczne gRPC).
  * **Komunikacja:** Backend łączy się z serwerem MCP przez oficjalny klient MCP i transport Streamable HTTP z jawnym `timeout`. Do pozostałych żądań HTTP używamy `httpx.AsyncClient` z jawnym `timeout`.
  * Agent: Własna pętla agentowa (tool-calling loop / ReAct) napisana od zera. Brak LangChain/CrewAI.
  * Linter: Ruff
  * Testy: Pytest (z mockowaniem)
* **MCP Server (`mcp-server/`):** Python + oficjalne SDK Model Context Protocol.
  * Baza danych (przyszłość): PostgreSQL
* **Infrastruktura:** Docker (multi-stage), Docker Compose, Kubernetes (`k8s/`), HPA.
* **CI/CD:** GitHub Actions (lint -> unit -> docker build -> E2E).

## Przydatne komendy
### Konfiguracja
* Skopiuj `.env.example` do `.env.google`, jeśli plik `.env.google` jeszcze nie istnieje, i ustaw lokalnie `GOOGLE_API_KEY`.
* Instalacja narzędzi Python: `python -m pip install -r requirements-dev.txt` (z katalogu głównego).

### Frontend
* Instalacja zależności: `npm install` (z poziomu katalogu `frontend/`).
* Lintowanie i sprawdzenie formatowania: `npm run lint`.
* Build: `npm run build`.
* Testy E2E (Cypress, wymaga Node 22+): `npx cypress install` (jednorazowo, pobiera binarkę), potem `npm run e2e` z katalogu `frontend/`. Aplikacja musi działać pod `http://localhost:3000`, np. po `docker compose -f docker-compose.e2e.yml up --build` z katalogu głównego (backend z `LLM_MOCK_MODE=true`, bez Gemini). Zatrzymanie: `docker compose -f docker-compose.e2e.yml down`.

### Backend
* Uruchomienie testów: `python -m pytest tests/` (z poziomu katalogu `backend/`).
* `LLM_MOCK_MODE=true` — backend zwraca deterministyczną odpowiedź bez wywołania Gemini i MCP (używane w E2E).
* Linter i formatowanie: `ruff check src/ tests/` oraz `ruff format --check src/ tests/`.

### MCP Server
* Tworzenie środowiska wirtualnego: `python -m venv .venv` oraz aktywacja `.venv\Scripts\Activate.ps1`
* Uruchomienie testów: `python -m pytest tests/` (z poziomu katalogu `mcp-server/`)
* Linter (Ruff): `ruff check src/ tests/`
* Sprawdzenie formatowania: `ruff format --check src/ tests/`
