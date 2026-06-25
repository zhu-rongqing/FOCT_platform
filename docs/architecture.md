# Architecture

FOCT keeps Streamlit page files thin. Pages call services, services call data,
analysis, visualization, model, and report modules.

```text
pages/ -> src/services/ -> src/data|analysis|visualization|models|reports/
```

`app.py` is the main entry point. It initializes runtime folders, session state,
sidebar context, and the home overview.
