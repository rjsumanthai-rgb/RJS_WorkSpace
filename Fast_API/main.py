"""Wrapper entrypoint.

This file keeps backward compatibility so you can run the app with:

    uvicorn main:app --reload

It imports the FastAPI `app` object from `app.main`.
"""

from app.main import app  # re-export the FastAPI app from the package
