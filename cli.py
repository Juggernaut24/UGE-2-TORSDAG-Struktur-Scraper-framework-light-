import argparse
import json
import sys
from scrapers.common import setup_logging

import importlib

SCRAPERS = {
    "quotes_bs4": "scrapers.bs4.quotes",
    "country_bs4": "scrapers.bs4.country"
}

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="kør en specifik scraper.")
    parser.add_argument("--scraper", required=True, choices=SCRAPERS.keys(), help="Navnet på scraperen der skal køres")
    parser.add_argument("--query", required=False, default=None, help="Søgeord til filtrering (hvis understøttet)")

    args = parser.parse_args()

    module_path = SCRAPERS[args.scraper]

    try:
        mod = importlib.import_module(module_path)

        result = mod.run(query=args.query)

        print(json.dumps(result, indent=2, ensure_ascii=False))

        if not result["success"]:
            sys.exit(1)

    except ImportError:
        print(f"Fejl: kunne ikke finde modulete {module_path}")
        sys.exit(1)

    except AttributeError:
        print(f"Fejl: Modulet {module_path} mangler en 'run' funktion.")
        sys.exit(1)

if __name__ == "__main__":
    main()