"""
Python Mastery Roadmap Data
Structured curriculum from absolute beginner to master-level coder and app builder.
Used by generate_roadmap.py to produce PDF and DOCX deliverables.
"""

ROADMAP = {
    "title": "The Complete Python Mastery Roadmap",
    "subtitle": "From Beginner to Master-Level Coder and App Builder",
    "intro": (
        "This roadmap is a structured, end-to-end curriculum for becoming a "
        "master-level Python developer and full-stack application builder. "
        "It is organized into 12 progressive stages, each containing major "
        "topics and the granular sub-topics you should learn within them. "
        "Work through stages in order; revisit earlier ones whenever you "
        "build a new project."
    ),
    "stages": [
        {
            "stage": "Stage 1",
            "name": "Foundations & Environment Setup",
            "summary": "Get a working Python toolchain and learn the language basics.",
            "majors": [
                {
                    "title": "Python Installation & Tooling",
                    "minors": [
                        "Installing CPython (official) vs. distributions (Anaconda, Miniconda)",
                        "Python version management (pyenv, asdf)",
                        "Using the REPL and IPython",
                        "IDEs and editors: VS Code, PyCharm, Vim/Neovim",
                        "Linters and formatters: ruff, flake8, black, isort",
                        "Type checkers: mypy, pyright",
                        "Debugging tools: pdb, ipdb, debugpy",
                    ],
                },
                {
                    "title": "Syntax & Core Language Basics",
                    "minors": [
                        "Variables, identifiers, and naming conventions (PEP 8)",
                        "Indentation and code blocks",
                        "Comments and docstrings",
                        "Numeric types: int, float, complex",
                        "Booleans and truthiness",
                        "Strings, f-strings, and string methods",
                        "None and sentinel values",
                        "Basic input/output: input(), print()",
                        "Arithmetic, comparison, logical, and bitwise operators",
                    ],
                },
                {
                    "title": "Control Flow",
                    "minors": [
                        "if / elif / else",
                        "for loops and the range() function",
                        "while loops",
                        "break, continue, pass, else on loops",
                        "match / case (structural pattern matching, 3.10+)",
                        "Conditional (ternary) expressions",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 2",
            "name": "Data Structures & Collections",
            "summary": "Master the built-in containers and when to use each.",
            "majors": [
                {
                    "title": "Built-in Containers",
                    "minors": [
                        "Lists: indexing, slicing, mutation, methods",
                        "Tuples and immutability",
                        "Sets and frozensets",
                        "Dictionaries: keys, values, items, lookups",
                        "Strings as sequences",
                        "Bytes and bytearray",
                    ],
                },
                {
                    "title": "Comprehensions & Iteration",
                    "minors": [
                        "List, set, and dict comprehensions",
                        "Generator expressions",
                        "Nested comprehensions",
                        "enumerate, zip, reversed, sorted",
                        "any, all, sum, min, max",
                    ],
                },
                {
                    "title": "collections & specialized types",
                    "minors": [
                        "namedtuple",
                        "deque",
                        "Counter",
                        "defaultdict",
                        "OrderedDict (and modern dict ordering)",
                        "ChainMap",
                        "array.array and memoryview",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 3",
            "name": "Functions & Functional Programming",
            "summary": "Write reusable, composable code with functions.",
            "majors": [
                {
                    "title": "Function Fundamentals",
                    "minors": [
                        "Defining and calling functions",
                        "Positional, keyword, default, *args, **kwargs",
                        "Keyword-only and positional-only parameters",
                        "Return values and multiple returns (tuple unpacking)",
                        "Scope, LEGB rule, global, nonlocal",
                        "Docstrings and PEP 257",
                        "Type hints and annotations (PEP 484, 604)",
                    ],
                },
                {
                    "title": "Functional Tools",
                    "minors": [
                        "First-class functions and closures",
                        "Lambdas",
                        "map, filter, reduce (functools)",
                        "partial, lru_cache, cache, singledispatch",
                        "operator module",
                        "itertools (chain, islice, groupby, product, permutations, combinations)",
                        "Recursion and tail-call patterns",
                    ],
                },
                {
                    "title": "Decorators",
                    "minors": [
                        "Function decorators",
                        "Decorator factories (parameterized decorators)",
                        "functools.wraps and metadata preservation",
                        "Class-based decorators",
                        "Stacking decorators",
                        "Common patterns: timing, retry, caching, auth",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 4",
            "name": "Object-Oriented Programming",
            "summary": "Model your domain with classes and OOP principles.",
            "majors": [
                {
                    "title": "Classes & Instances",
                    "minors": [
                        "Class and instance attributes",
                        "__init__, __new__, __del__",
                        "self and bound methods",
                        "Class methods (@classmethod) and static methods (@staticmethod)",
                        "Properties and @property, setter, deleter",
                        "Encapsulation and name-mangling (_x, __x)",
                    ],
                },
                {
                    "title": "Inheritance & Polymorphism",
                    "minors": [
                        "Single and multiple inheritance",
                        "MRO (Method Resolution Order) and super()",
                        "Mixins and composition over inheritance",
                        "Abstract Base Classes (abc module)",
                        "Protocols and structural subtyping (typing.Protocol)",
                        "Duck typing and EAFP vs. LBYL",
                    ],
                },
                {
                    "title": "Special / Dunder Methods",
                    "minors": [
                        "__repr__, __str__, __format__",
                        "__eq__, __hash__, __lt__ and total_ordering",
                        "__len__, __iter__, __next__, __contains__",
                        "__getitem__, __setitem__, __delitem__",
                        "__call__, __enter__/__exit__",
                        "__getattr__, __setattr__, __getattribute__",
                        "Operator overloading (__add__, __mul__, etc.)",
                    ],
                },
                {
                    "title": "Modern Class Tools",
                    "minors": [
                        "dataclasses and field()",
                        "frozen and slots dataclasses",
                        "attrs and pydantic models",
                        "Enums (enum.Enum, IntEnum, Flag, StrEnum)",
                        "Metaclasses and __init_subclass__",
                        "Descriptors (data and non-data)",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 5",
            "name": "Modules, Packages & Project Structure",
            "summary": "Organize code into shippable, installable units.",
            "majors": [
                {
                    "title": "Modules & Imports",
                    "minors": [
                        "import statements and the import system",
                        "Absolute vs. relative imports",
                        "__name__ == '__main__' idiom",
                        "sys.path and site-packages",
                        "Namespace packages",
                        "Reloading modules (importlib)",
                    ],
                },
                {
                    "title": "Packaging & Distribution",
                    "minors": [
                        "pyproject.toml (PEP 517/518/621)",
                        "setuptools, hatchling, flit, poetry-core",
                        "Building wheels and sdists",
                        "Versioning (SemVer, calver) and changelogs",
                        "Publishing to PyPI and TestPyPI",
                        "Entry points and CLI scripts",
                    ],
                },
                {
                    "title": "Virtual Environments & Dependency Management",
                    "minors": [
                        "venv and virtualenv",
                        "pip and pip-tools",
                        "Poetry, PDM, uv, Hatch",
                        "Conda environments",
                        "Lockfiles and reproducible installs",
                        "Resolving dependency conflicts",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 6",
            "name": "Errors, Files & I/O",
            "summary": "Handle the messy real world: failures, files, and data formats.",
            "majors": [
                {
                    "title": "Exceptions & Error Handling",
                    "minors": [
                        "try / except / else / finally",
                        "Built-in exception hierarchy",
                        "Raising and chaining (raise ... from ...)",
                        "Custom exception classes",
                        "Exception groups and except* (3.11+)",
                        "Context managers (with) and contextlib",
                        "Logging best practices (logging module)",
                    ],
                },
                {
                    "title": "File & Path I/O",
                    "minors": [
                        "open(), read modes, encodings",
                        "Text vs. binary files",
                        "pathlib.Path (modern path handling)",
                        "os and os.path",
                        "shutil for file operations",
                        "tempfile for temporary files",
                        "glob and fnmatch",
                    ],
                },
                {
                    "title": "Data Formats & Serialization",
                    "minors": [
                        "JSON (json module)",
                        "CSV (csv module)",
                        "TOML (tomllib in 3.11+, tomli for older)",
                        "YAML (PyYAML, ruamel.yaml)",
                        "XML and HTML (xml.etree, lxml, BeautifulSoup)",
                        "Pickle and shelve (and their security risks)",
                        "MessagePack, Protocol Buffers, Avro",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 7",
            "name": "Iterators, Generators & Concurrency",
            "summary": "Process streams of data and run work in parallel.",
            "majors": [
                {
                    "title": "Iterators & Generators",
                    "minors": [
                        "Iterator protocol (__iter__, __next__)",
                        "Generator functions and yield",
                        "Generator delegation with yield from",
                        "Coroutines built on generators (legacy)",
                        "Lazy evaluation patterns",
                        "itertools deep dive",
                    ],
                },
                {
                    "title": "Threading & Multiprocessing",
                    "minors": [
                        "The GIL: what it is and when it matters",
                        "threading module and locks/semaphores",
                        "queue.Queue for producer/consumer",
                        "multiprocessing and process pools",
                        "concurrent.futures (ThreadPoolExecutor, ProcessPoolExecutor)",
                        "Shared memory and IPC",
                        "Sub-interpreters and free-threaded Python (3.12+/3.13+)",
                    ],
                },
                {
                    "title": "Async / Await",
                    "minors": [
                        "async def, await, event loops",
                        "asyncio fundamentals (tasks, gather, wait)",
                        "Async context managers and iterators",
                        "TaskGroups and asyncio.timeout (3.11+)",
                        "Async libraries: httpx, aiohttp, anyio, trio",
                        "Bridging sync and async code",
                        "Structured concurrency patterns",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 8",
            "name": "Testing, Quality & Tooling",
            "summary": "Ship code you can trust and maintain.",
            "majors": [
                {
                    "title": "Testing",
                    "minors": [
                        "unittest basics",
                        "pytest fundamentals and fixtures",
                        "Parametrized tests",
                        "Mocking with unittest.mock",
                        "Property-based testing with Hypothesis",
                        "Coverage with coverage.py / pytest-cov",
                        "Snapshot testing and golden files",
                        "Integration and end-to-end testing",
                        "Test doubles, fakes, stubs, spies",
                    ],
                },
                {
                    "title": "Code Quality & Static Analysis",
                    "minors": [
                        "PEP 8 and style guides",
                        "ruff (lint + format) and black",
                        "mypy / pyright strict modes",
                        "bandit for security linting",
                        "pre-commit hooks",
                        "Cyclomatic complexity and radon",
                    ],
                },
                {
                    "title": "Debugging & Profiling",
                    "minors": [
                        "pdb / ipdb / breakpoint()",
                        "Logging vs. printing",
                        "cProfile, profile, pstats",
                        "line_profiler and memory_profiler",
                        "py-spy and Scalene for production profiling",
                        "tracemalloc for memory leaks",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 9",
            "name": "Databases & Data Layer",
            "summary": "Persist, query, and migrate data correctly.",
            "majors": [
                {
                    "title": "Relational Databases",
                    "minors": [
                        "SQL fundamentals (SELECT, JOIN, indexes, transactions)",
                        "sqlite3 stdlib module",
                        "PostgreSQL with psycopg / asyncpg",
                        "MySQL/MariaDB with mysqlclient or PyMySQL",
                        "SQLAlchemy Core and ORM",
                        "SQLModel and Tortoise ORM",
                        "Migrations with Alembic",
                        "Connection pooling and N+1 problems",
                    ],
                },
                {
                    "title": "NoSQL & Specialized Stores",
                    "minors": [
                        "Redis (caching, queues, pub/sub)",
                        "MongoDB with PyMongo / Motor",
                        "Elasticsearch / OpenSearch",
                        "DynamoDB and other cloud KV stores",
                        "Vector databases (pgvector, Pinecone, Weaviate, Qdrant)",
                        "Time-series databases (InfluxDB, TimescaleDB)",
                    ],
                },
                {
                    "title": "Data Engineering Foundations",
                    "minors": [
                        "ETL/ELT patterns",
                        "pandas and Polars for tabular data",
                        "PyArrow and Parquet",
                        "Dask and Ray for distributed compute",
                        "Workflow orchestration (Airflow, Prefect, Dagster)",
                        "Streaming (Kafka, Kinesis) with Python clients",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 10",
            "name": "Web, APIs & App Building",
            "summary": "Build the apps users actually interact with.",
            "majors": [
                {
                    "title": "Web Frameworks",
                    "minors": [
                        "Flask and Quart",
                        "FastAPI (async, type-driven)",
                        "Django (batteries-included) and DRF",
                        "Starlette and ASGI internals",
                        "Litestar / Sanic / Tornado",
                        "Templating (Jinja2)",
                        "Server config: gunicorn, uvicorn, hypercorn",
                    ],
                },
                {
                    "title": "API Design & Integration",
                    "minors": [
                        "REST principles and resource modeling",
                        "OpenAPI / Swagger documentation",
                        "GraphQL (Strawberry, Graphene, Ariadne)",
                        "gRPC and Protocol Buffers",
                        "WebSockets and Server-Sent Events",
                        "Webhooks and event-driven APIs",
                        "Authentication: JWT, OAuth2, OIDC, API keys",
                        "Rate limiting, pagination, versioning",
                    ],
                },
                {
                    "title": "Frontend & Full-Stack Glue",
                    "minors": [
                        "HTMX + server-rendered Python",
                        "htmy, Reflex, Streamlit, Gradio for Python-first UIs",
                        "Integrating with React/Vue/Svelte frontends",
                        "Static site generation (Pelican, MkDocs)",
                        "Forms, validation, CSRF",
                        "Sessions, cookies, and auth flows",
                    ],
                },
                {
                    "title": "Desktop, Mobile & CLI Apps",
                    "minors": [
                        "CLI tools: argparse, click, typer, rich, textual",
                        "Desktop GUIs: Tkinter, PyQt/PySide, Kivy, wxPython, Toga",
                        "Mobile via BeeWare and Kivy",
                        "Packaging desktop apps (PyInstaller, Briefcase, Nuitka)",
                        "Game development: pygame, Arcade, Panda3D",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 11",
            "name": "DevOps, Cloud & Production",
            "summary": "Deploy, observe, and scale Python in the real world.",
            "majors": [
                {
                    "title": "Version Control & Collaboration",
                    "minors": [
                        "Git fundamentals (branches, rebase, merge)",
                        "GitHub/GitLab workflows and PR etiquette",
                        "Semantic commits and changelogs",
                        "Code review practices",
                        "Trunk-based vs. GitFlow",
                    ],
                },
                {
                    "title": "Containers & Deployment",
                    "minors": [
                        "Docker images and multi-stage builds",
                        "Docker Compose for local stacks",
                        "Kubernetes basics (Deployments, Services, Ingress)",
                        "Helm charts and Kustomize",
                        "Serverless: AWS Lambda, GCP Cloud Functions, Azure Functions",
                        "PaaS: Fly.io, Render, Railway, Heroku",
                    ],
                },
                {
                    "title": "CI/CD & Automation",
                    "minors": [
                        "GitHub Actions, GitLab CI, CircleCI",
                        "Build/test/release pipelines",
                        "Matrix builds across Python versions",
                        "Automated PyPI publishing",
                        "Infrastructure as Code: Terraform, Pulumi (Python)",
                    ],
                },
                {
                    "title": "Observability & Reliability",
                    "minors": [
                        "Structured logging (structlog, loguru)",
                        "Metrics with Prometheus / OpenTelemetry",
                        "Distributed tracing (OTel, Jaeger)",
                        "Error tracking (Sentry)",
                        "Health checks, readiness, liveness",
                        "Graceful shutdown and signal handling",
                        "Feature flags and progressive delivery",
                    ],
                },
                {
                    "title": "Security",
                    "minors": [
                        "OWASP Top 10 for Python web apps",
                        "Secrets management (Vault, AWS SM, doppler)",
                        "Dependency vulnerability scanning (pip-audit, Safety)",
                        "Secure deserialization (avoid pickle on untrusted data)",
                        "Cryptography with cryptography / PyNaCl",
                        "Input validation and sanitization",
                        "AuthN/AuthZ patterns and least privilege",
                    ],
                },
            ],
        },
        {
            "stage": "Stage 12",
            "name": "Specializations & Mastery",
            "summary": "Pick deep tracks once the foundation is solid.",
            "majors": [
                {
                    "title": "Data Science & Machine Learning",
                    "minors": [
                        "NumPy and vectorized computing",
                        "pandas / Polars deep dive",
                        "Visualization: matplotlib, seaborn, plotly, altair",
                        "scikit-learn classical ML",
                        "Deep learning: PyTorch, TensorFlow/Keras, JAX",
                        "Hugging Face Transformers and Datasets",
                        "MLOps: MLflow, DVC, Weights & Biases",
                        "Model serving: BentoML, TorchServe, Triton",
                    ],
                },
                {
                    "title": "AI Application Engineering",
                    "minors": [
                        "LLM APIs (OpenAI, Anthropic, Bedrock, Gemini)",
                        "Prompt engineering and structured outputs",
                        "Frameworks: LangChain, LlamaIndex, DSPy, Haystack",
                        "Retrieval-Augmented Generation (RAG)",
                        "Agents and tool use",
                        "Evaluation and guardrails",
                        "Vector embeddings and similarity search",
                    ],
                },
                {
                    "title": "Performance & Systems",
                    "minors": [
                        "Big-O analysis in Python",
                        "C extensions: ctypes, cffi, CPython C API",
                        "Cython and Numba",
                        "Rust extensions via PyO3 / maturin",
                        "PyPy and alternative interpreters",
                        "Memory model and reference counting",
                        "Profiling-guided optimization",
                    ],
                },
                {
                    "title": "Architecture & Design",
                    "minors": [
                        "SOLID, DRY, KISS, YAGNI",
                        "Design patterns in idiomatic Python",
                        "Clean Architecture / Hexagonal / Ports & Adapters",
                        "Domain-Driven Design",
                        "Event-driven and CQRS architectures",
                        "Microservices vs. modular monoliths",
                        "Twelve-Factor App principles",
                    ],
                },
                {
                    "title": "Career & Continuous Growth",
                    "minors": [
                        "Reading CPython source and PEPs",
                        "Contributing to open source",
                        "Writing technical blog posts and talks",
                        "Mentoring and code reviews",
                        "Building a portfolio of shipped apps",
                        "Staying current: PyCon, podcasts, newsletters",
                    ],
                },
            ],
        },
    ],
    "capstone_projects": [
        "CLI tool published to PyPI with tests and CI",
        "REST API with FastAPI + PostgreSQL + Docker, deployed to the cloud",
        "Full-stack web app (Django or FastAPI + frontend) with auth and payments",
        "Async web scraper / data pipeline with retries and rate limiting",
        "Real-time app using WebSockets (chat, dashboard, or game lobby)",
        "ML-powered app: train a model, serve it via API, build a UI",
        "LLM application with RAG over your own documents",
        "Desktop or mobile app packaged for end users",
        "Open-source contribution to a project you use",
    ],
}
