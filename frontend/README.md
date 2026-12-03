# React + TypeScript + Vite

## Czat z agentem

Uruchom backend i MCP przez `docker compose up -d backend` w katalogu
głównym repozytorium. W katalogu `frontend` uruchom `npm install` oraz
`npm run dev`, a następnie otwórz adres podany przez Vite.

Przed pierwszym uruchomieniem skopiuj plik `.env.example` do `.env.google`
i wpisz swój klucz Gemini. Nie nadpisuj istniejącego pliku `.env.google`
i nie umieszczaj klucza w repozytorium.

Vite przekazuje żądania `/api` do backendu na `localhost:8000`. Gdy
frontend jest uruchomiony przez Docker Compose, Nginx przekazuje je do
serwisu `backend`. Historia rozmowy jest przechowywana w pamięci
przeglądarki tylko do odświeżenia strony.

Agent może porównać opisany w czacie plan z prognozą Open-Meteo na
siedem dni, łącznie z bieżącym dniem w strefie czasowej miejsca.
Zmiany są jedynie propozycjami: aplikacja nie zapisuje planu ani nie
wysyła automatycznych powiadomień. Dostępność biletów i godziny otwarcia
trzeba sprawdzić osobno.

Uruchom `npm run lint`, aby sprawdzić kod za pomocą ESLint i Prettier.
Polecenie `npm run lint:fix` automatycznie poprawia obsługiwane problemy.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).
