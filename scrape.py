#!/usr/bin/env python3
"""
Apple Documentation Scraper - Main Entry Point

This is the primary script for scraping Apple's developer documentation.
It provides a clean interface to the comprehensive scraping system.

Usage:
    python3 scrape.py                    # Interactive mode with prompts
    python3 scrape.py --all --yes        # Scrape all frameworks without prompts
    python3 scrape.py --frameworks SwiftUI UIKit --yes  # Specific frameworks
    python3 scrape.py --dry-run          # Preview what would be scraped

Examples:
    # Scrape all 342+ frameworks (production run):
    python3 scrape.py --all --yes
    
    # Scrape specific frameworks:
    python3 scrape.py --frameworks SwiftUI UIKit Foundation --yes
    
    # Resume interrupted scraping, from a given framework:
    python3 scrape.py --resume SwiftUI --yes

    # Only a DocC site (scraper/site.py DOCC_SITES; --all includes them all):
    python3 scrape.py --sites swift-org --yes
    python3 scrape.py --sites spi-carekit spi-swift-log --yes   # Swift Package Index packages

Exit code: 0 for a clean run, 1 for an error of ours (e.g. a failed request
that blocked a framework's cleanup), 2 if it stopped before scraping (a
failed or short framework list, an unknown --frameworks or --sites name or
--resume target, a DocC namespace colliding with another dir), 130 if
interrupted (see scrape_everything).
"""

import sys
import os

# Add scripts directory to path so we can import utilities
scripts_dir = os.path.join(os.path.dirname(__file__), 'scripts', 'utilities')
sys.path.insert(0, scripts_dir)

try:
    from scrape_all_frameworks import scrape_everything
    from scraper.config import Config
    from scraper.utils.logger import set_log_level
    import asyncio
    
    if __name__ == "__main__":
        set_log_level(Config.LOG_LEVEL)
        # Simply delegate to the main scraper; its result is the exit code
        sys.exit(asyncio.run(scrape_everything()))
        
except ImportError as e:
    print(f"❌ Error importing scraper module: {e}")
    print("💡 Make sure all dependencies are installed: pip install -r requirements.txt")
    sys.exit(1)
except KeyboardInterrupt:
    print("\n⏹️  Scraping interrupted by user")
    sys.exit(130)
except Exception as e:
    print(f"❌ Error running scraper: {e}")
    sys.exit(1)