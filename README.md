# 🤖 Ahmad LLM Class 1 — Python, Pydantic & FastAPI Basics

Beginner-friendly class material for learning **Pydantic v2** and **FastAPI** with Python, created by **[Ahmad Basit](https://ahmadbasit.com)**.

🌐 **Website:** [ahmadbasit.com](https://ahmadbasit.com)

---

## 📂 Project Structure

```
ahmad-llm-class1/
├── 01_basics/                  # Pydantic lessons (1 to 10) + detailed guide
│   ├── README.md               # Full Pydantic guide (Roman Urdu)
│   ├── first_model.py          # BaseModel — first model
│   ├── product_model.py        # Default values
│   ├── field_example.py        # List, Dict, Optional
│   ├── nested_model.py         # Nested models
│   ├── employee_model.py       # Field() rules
│   ├── field_validation.py     # field_validator & model_validator
│   ├── computed_property.py    # computed_field
│   ├── advance_validators.py   # Advanced validators
│   ├── advance_nested_model.py # Large nested models
│   └── self_reference.py       # Self-referencing models
├── src/ahmad_llm_class1/       # Package entry point
├── class1.py                   # Simple FastAPI app
├── pyproject.toml
└── uv.lock
```

## 🚀 Getting Started

This project uses [uv](https://docs.astral.sh/uv/) and Python 3.14.

```bash
# Install dependencies
uv sync

# Run a Pydantic lesson
uv run python 01_basics/first_model.py

# Start the FastAPI server
uv run fastapi dev class1.py
```

Then open:

- http://127.0.0.1:8000 → app
- http://127.0.0.1:8000/work-order → sample work order
- http://127.0.0.1:8000/docs → interactive API docs

## 📚 Lessons

Start with the detailed guide in [01_basics/README.md](01_basics/README.md). It covers what Pydantic is, why it is used, and lessons 1 to 10, with homework at the end.

## 👨‍💻 Author

**Ahmad Basit**

- 🌐 Website: [https://ahmadbasit.com](https://ahmadbasit.com)
- 💻 GitHub: [@MianAhmadBasit](https://github.com/MianAhmadBasit)

---

⭐ If this helped you, star the repo and visit [ahmadbasit.com](https://ahmadbasit.com) for more.
