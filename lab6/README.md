# Лабораторна 6. Генерація, доповнена пошуком (RAG)

| Файл | Зміст |
|---|---|
| `01_embeddings.ipynb` | демо 1 + експерименти й відповіді на питання 1–10 |
| `02_rag_from_scratch.ipynb` | демо 2 + експерименти й відповіді на питання 11–20 |
| `03_rag_langchain_eval.ipynb` | демо 3 + експерименти й відповіді на питання 21–30 |
| `rag_project.ipynb` | власна RAG-система над документацією Ollama, бенчмарк, аналіз відмов, Gradio-інтерфейс і звіт 1.8 |
| `ollama_docs/` | корпус: `docs/` з [ollama/ollama](https://github.com/ollama/ollama) на коміті з `SOURCE_COMMIT.txt` (ліцензія MIT, `LICENSE`) |

Векторний індекс, кеш ембедингів (`rag_cache/`), PDF демо-ноутбуків (`ztu_pdfs/`, завантажуються з docs.ztu.edu.ua) і ваги моделей у репозиторій не додано.

## Як запустити

Ноутбуки виконано локально: GTX 1650 (4 ГБ), 16 ГБ RAM, Python 3.13.

```bash
pip install torch --index-url https://download.pytorch.org/whl/cu126
pip install "sentence-transformers>=5" pypdf langchain-core langchain-text-splitters langchain-community \
    langchain-huggingface langchain-openai faiss-cpu rank_bm25 gradio openai pandas matplotlib
```

Генерація йде через [Ollama](https://ollama.com) (OpenAI-сумісний ендпойнт `http://localhost:11434/v1`):

```bash
ollama pull qwen3:4b-instruct-2507-q4_K_M
# Modelfile-и лежать у теці modelfiles/
ollama create qwen3-4b-rag       -f modelfiles/Modelfile      # num_ctx 8192 (демо 2: експеримент з k = 15)
ollama create qwen3-4b-rag4k     -f modelfiles/Modelfile4k    # num_ctx 4096 (rag_project)
ollama create qwen3-4b-rag4k-cpu -f modelfiles/ModelfileCpu   # num_ctx 4096, num_gpu 0 (демо 3)
```
