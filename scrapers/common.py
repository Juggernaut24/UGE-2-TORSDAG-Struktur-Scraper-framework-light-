"""
scrapers/common.py

Dette fil håndterer standardisering af output, fejlhåndtering og logning.

"""

import time
import logging
import traceback
from typing import Dict, Any, Callable

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )

def base_response() -> Dict[str, Any]:
    return {
        "success": False,
        "data": [],
        "error": None,
        "duration": 0.0,
        "source": None
    }

def execution_wrapper(func: Callable, source_name: str, *args, **kwargs) -> Dict[str, Any]:

    result = base_response()
    result["source"] = source_name

    start_time = time.time()
    logger = logging.getLogger(source_name)

    try:
        logger.info(f"starting scrape for: {source_name}")
        data = func(*args, **kwargs)

        result["success"] = True
        result["data"] = data
        logger.info(f"Successfully scraped {len(data)} items.")

    except Exception as e:
        result["success"] = False
        result["error"] = str(e)

        logger.error(f"Error scraping {source_name}: {e}")
        logger.debug(traceback.format_exc())

    finally:
        end_time = time.time()
        result["duration"] = round(end_time - start_time, 4)
        logger.info(f"Finished in {result['duration']}s")

    return result