# rag/load_all_pdfs.py

import os

from pdf_loader import (
    load_pdf
)


def load_all_pdfs():

    documents = []

    for file in os.listdir(
        "documents"
    ):

        if file.endswith(
            ".pdf"
        ):

            path = (
                f"documents/{file}"
            )

            docs = load_pdf(
                path
            )

            documents.extend(
                docs
            )

    return documents