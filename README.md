# BMI Calculator — Docker + Google Cloud Run

Prosta aplikacja webowa BMI Calculator napisana w Pythonie/Flask,
skonteneryzowana w Dockerze i wdrożona na Google Cloud Run.

## Struktura projektu

```
.
├── app.py                # Aplikacja Flask
├── templates/
│   └── index.html        # Szablon HTML
├── requirements.txt      # Zależności Pythona
├── Dockerfile            # Definicja obrazu Docker
└── .dockerignore
```

---

## Wymagania wstępne

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Google Cloud SDK (`gcloud`)](https://cloud.google.com/sdk/docs/install)
- Konto Google Cloud z aktywnym projektem i włączonym rozliczeniem

---

## Krok 1 — Lokalne uruchomienie (opcjonalne)

```bash
pip install -r requirements.txt
python app.py
# http://localhost:8080
```

---

## Krok 2 — Budowanie i testowanie obrazu Docker lokalnie

```bash
docker build -t bmi-calculator .
docker run -p 8080:8080 bmi-calculator
# http://localhost:8080
```

---

## Krok 3 — Konfiguracja Google Cloud

```bash
# Zaloguj się
gcloud auth login

# Ustaw projekt (zastąp YOUR_PROJECT_ID)
gcloud config set project YOUR_PROJECT_ID

# Włącz wymagane usługi
gcloud services enable run.googleapis.com artifactregistry.googleapis.com
```

---

## Krok 4 — Publikacja obrazu w Google Artifact Registry

```bash
# Utwórz repozytorium (jednorazowo)
gcloud artifacts repositories create bmi-repo \
    --repository-format=docker \
    --location=europe-central2 \
    --description="BMI Calculator images"

# Skonfiguruj Docker do uwierzytelniania z GCP
gcloud auth configure-docker europe-central2-docker.pkg.dev

# Otaguj i wypchnij obraz
docker tag bmi-calculator \
    europe-central2-docker.pkg.dev/YOUR_PROJECT_ID/bmi-repo/bmi-calculator:latest

docker push \
    europe-central2-docker.pkg.dev/YOUR_PROJECT_ID/bmi-repo/bmi-calculator:latest
```

---

## Krok 5 — Wdrożenie na Google Cloud Run

```bash
gcloud run deploy bmi-calculator \
    --image europe-central2-docker.pkg.dev/YOUR_PROJECT_ID/bmi-repo/bmi-calculator:latest \
    --platform managed \
    --region europe-central2 \
    --allow-unauthenticated \
    --port 8080 \
    --memory 256Mi \
    --cpu 1 \
    --min-instances 0 \
    --max-instances 3
```

Po zakończeniu polecenie wypisze publiczny URL, np.:
```
Service URL: https://bmi-calculator-xxxxxxxxxx-lm.a.run.app
```

---

## Krok 6 — Szybka ścieżka: `gcloud run deploy` z lokalnego kodu (bez ręcznego push)

Google Cloud Build może zbudować i wdrożyć w jednym kroku:

```bash
gcloud run deploy bmi-calculator \
    --source . \
    --platform managed \
    --region europe-central2 \
    --allow-unauthenticated \
    --port 8080 \
    --memory 256Mi
```

> Wymaga włączonej usługi `cloudbuild.googleapis.com`.

---

## Usunięcie zasobów (cleanup)

```bash
# Usuń serwis Cloud Run
gcloud run services delete bmi-calculator --region europe-central2

# Usuń repozytorium obrazów
gcloud artifacts repositories delete bmi-repo --location=europe-central2
```
