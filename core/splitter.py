import logging
import os

logger = logging.getLogger(__name__)

def split_file(input_path, lines_per_file, output_dir) -> list[str]:
