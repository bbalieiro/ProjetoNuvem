import logging
from .process import process_data


def main(inputblob: bytes):
logging.info("Arquivo recebido pela Azure Function.")
process_data(inputblob)